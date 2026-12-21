// Exercise the recorded decisions with no network connection.
const assert = require("node:assert/strict")
const {readFileSync, mkdirSync} = require("node:fs")
const {resolve} = require("node:path")
const {pathToFileURL} = require("node:url")
const browserName = process.env.BROWSER || "chromium"
const engine = require("playwright")[browserName]
const root = resolve(__dirname, "..")
const book = process.argv.includes("--book")
const url = pathToFileURL(resolve(root, book ? "editions/behind-the-scriptures.html" : "evidence/attribution.html")).href
const rows = JSON.parse(readFileSync(resolve(root, "evidence/attribution.json"),"utf8")).trials

async function exercise() {
  const browser = await engine.launch(browserName === "chromium" && process.env.CHROME
    ? {executablePath:process.env.CHROME} : {})
  try {
    mkdirSync(resolve(root, "build"), {recursive: true})
    for (const width of [1050,390,320]) {
      const page = await browser.newPage({viewport:{width, height:900}, offline:true})
      const unexpected = []
      page.on("request", r => { if (!r.url().startsWith("file:")) unexpected.push(r.url()) })
      page.on("pageerror", e => unexpected.push(e.message))
      await page.goto(url)
      await page.locator("#attribution").waitFor({timeout:5000})
      const panel = page.locator("#attribution")
      assert.equal(await panel.getByRole("combobox").count(), 3)
      if(book) await panel.evaluate(el=>window.scrollTo(0,scrollY+el.getBoundingClientRect().top-72))
      await page.screenshot({path:resolve(root, "build/objection-" + (book?"book-":"") + browserName + "-" + width + ".png"),fullPage:!book})
      await panel.locator("summary").click()
      const fields = ["copy", "definition", "claims"]
      const controls = fields.map(name => panel.locator('select[name="' + name + '"]'))
      async function verify(i) {
        const row = rows[i]
        for (const j of [0,1,2]) assert.equal(await controls[j].inputValue(), row[fields[j]])
        const accepted = row.exit === 0
        const expected = accepted ? (i === 3 ? "match" : "review") : "failed"
        assert.equal(await panel.getAttribute("data-decision"), expected)
        assert.equal(await panel.locator("code").textContent(), row.sha256)
        const words = await panel.locator(".copies bdi").allTextContents()
        assert.deepEqual(words,[(i < 4 ? "רבה" : "רבא") + " בר עולא",(i < 8 ? "רבה" : "רבא") + " בר עולא"])
        assert.equal((await panel.locator("output strong").textContent()).includes("accepted"), accepted)
        assert.equal((await panel.locator(".machine").textContent()).includes("19 and 26"), !accepted)
        assert.equal((await panel.locator(".editor").textContent()).includes("reading we kept"), i === 3)
        assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth),true)
      }
      await verify(3)
      for (let i = 0; i < 12; ++i) {
        for (const j of [0,1,2]) await controls[j].selectOption(rows[i][fields[j]])
        await verify(i)
        if (process.env.AXE_PATH && [0,1,3].includes(i)) {
          if (!await page.evaluate(() => !!window.axe)) await page.addScriptTag({path:process.env.AXE_PATH})
          const violations = await page.evaluate(async () => {
            const report = await axe.run({runOnly:{type:"tag",values:["wcag2a","wcag2aa","wcag21a","wcag21aa","wcag22aa","best-practice"]}})
            return report.violations.map(v => [v.id,v.nodes.map(n => n.target)])
          })
          assert.deepEqual(violations,[])
        }
      }
      await panel.locator(".next").click()
      await verify(0)
      await panel.locator(".again").click()
      await verify(3)
      assert.deepEqual(unexpected,[])
      console.log(browserName, width, "All twelve input files, word pairs and verdicts matched.")
      await page.close()
    }
  } finally {
    await browser.close()
  }
}
exercise().catch(e => {console.error(e); process.exitCode = 1})
