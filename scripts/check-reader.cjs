// Optional browser checks. Install Playwright with Chromium, then run with Node.
const { chromium } = require("playwright")
const assert = require("node:assert/strict")
const path = require("node:path")
const fs = require("node:fs")
const { pathToFileURL } = require("node:url")
const root=path.resolve(__dirname,"..")
const file=pathToFileURL(path.join(root,"editions/behind-the-scriptures.html")).href
const count=fs.readdirSync(path.join(root,"book")).filter(f=>f.endsWith(".md")).length
;(async () => {
  const browser=await chromium.launch({executablePath:process.env.CHROME || undefined})
  try {
    for (const [width,height] of [[1420,920],[390,844],[320,740]]) {
      const page=await browser.newPage({viewport:{width,height}})
      const errors=[]
      page.on("pageerror", err=>errors.push(err.message))
      const net=[]
      page.on("request", req=>{if(req.url().startsWith("http"))net.push(req.url())})
      await page.goto(file)
      assert.equal(await page.locator(".level1").count(),count)
      assert.equal(await page.locator("#rail nav a").count(),count)
      assert.equal(await page.locator("#front img").evaluate(img=>img.naturalWidth),1520)
      assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width)
      assert.equal(await page.evaluate(()=>[...document.querySelectorAll("a[href^='#']")].every(a=>document.getElementById(a.hash.slice(1)))),true)
      await page.screenshot({path:path.join(root,"build","reader-"+width+".png")})
      await page.locator(".begin").click()
      await page.waitForSelector("#rail nav a[aria-current]",{state:"attached"})
      const initial=await page.locator("body").evaluate(e=>parseFloat(getComputedStyle(e).fontSize))
      await page.locator("#larger").click()
      assert.ok(await page.locator("body").evaluate(e=>parseFloat(getComputedStyle(e).fontSize))>initial)
      await page.locator("#smaller").click()
      if(width<930)await page.locator("#toggle").click()
      await page.locator("#rail nav a").filter({hasText:"A reader at the bench"}).click()
      if(width<930)await page.locator("#rail").waitFor({state:"hidden"})
      const pencil = page.locator("#the-pencil")
      const control = pencil.locator(".exercise input")
      await control.check()
      assert.equal(await pencil.locator(".changed").count(),3)
      assert.equal(await pencil.locator("tbody tr").nth(2).locator("td").nth(2).textContent(),"yes")
      await page.evaluate(()=>document.querySelector("#the-pencil .tablebox").scrollIntoView({block:"center"}))
      await page.screenshot({path:path.join(root,"build","test-"+width+".png")})
      await control.uncheck()
      assert.equal(await pencil.locator(".changed").count(),0)
      const lamps = page.locator(".frogs input")
      const answers = page.locator(".frogs .windows b")
      assert.deepEqual(await answers.allTextContents(), ["No","Yes"])
      await page.locator(".frogs").scrollIntoViewIfNeeded()
      await page.screenshot({path:path.join(root,"build","river-"+width+".png")})
      for (let mask=0;mask<8;mask++) {
        for (let i=0;i<3;i++) await lamps.nth(i).setChecked(Boolean(mask & (1<<i)))
        assert.deepEqual(await answers.allTextContents(), [mask&3 ? "Yes":"No",mask ? "Yes":"No"])
        assert.match(await page.locator(".frogs output").textContent(),mask&3 ? /Six settings/:/Only one/)
      }
      const experiments=page.locator(".lions")
      const options=experiments.locator("input")
      assert.equal(await options.count(),6)
      const expected=[/5 proofs passed.+4,696/,/identical/,/All five reports changed/,
        /rejected both directions/,/6 proofs passed.+4,699/,/new proposition false/]
      for (let i=0;i<6;i++) {
        await options.nth(i).check()
        assert.deepEqual(await experiments.locator("dd b").allTextContents(),
          [i===1 ? "Ahasuerus":"Haman",i===2 || i===5 ? "dog":"lion",i===3 ? "dog":"lion"])
        assert.equal(await experiments.locator(".edited").count(), i===0 || i===4 ? 0 : 1)
        assert.equal(await experiments.locator(".refused").count(), i===3 || i===5 ? 1 : 0)
        assert.match(await experiments.locator("output").textContent(),expected[i])
        assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width)
      }
      await experiments.evaluate(e=>e.scrollIntoView({block:"center"}))
      await page.screenshot({path:path.join(root,"build","lions-"+width+".png")})
      await options.nth(0).focus()
      await page.keyboard.press("ArrowRight")
      assert.equal(await options.nth(1).isChecked(),true)
      assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width)
      assert.deepEqual(net,[])
      assert.deepEqual(errors,[])
      await page.close()
      console.log("Passed at",width)
    }
  } finally { await browser.close() }
})().catch(e=>{console.error(e);process.exitCode=1})
