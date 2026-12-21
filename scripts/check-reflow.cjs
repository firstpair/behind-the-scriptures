// Exercise the actual EPUB spine at phone and tablet widths, with larger type.
const { chromium } = require("playwright")
const assert = require("node:assert/strict")
const fs = require("node:fs")
const os = require("node:os")
const path = require("node:path")
const { pathToFileURL } = require("node:url")
const { execFileSync } = require("node:child_process")
const dir = path.resolve(__dirname, "..", process.argv[2] || "editions")
const book = path.join(dir, "behind-the-scriptures.epub")
const profiles = [[320,16],[320,22],[320,28],[320,32],[375,19],[375,32],[640,24]]

async function check(page, filename, chapter) {
  await page.goto(pathToFileURL(filename).href)
  for (const [width, size] of profiles) {
    await page.setViewportSize({width, height:720})
    const issues = await page.evaluate(async ({size, chapter}) => {
      document.documentElement.style.fontSize = size+"px"
      await document.fonts.ready
      const issues = []
      if (document.documentElement.scrollWidth > innerWidth+1) issues.push("wide page")
      for (const el of document.querySelectorAll("h1,h2,h3,a,p,pre,table,div,span,code,td,th,li")) {
        const box = el.getBoundingClientRect()
        if (box.right > innerWidth+1 || box.left < -1 || el.scrollWidth > el.clientWidth+1) {
          issues.push(el.tagName+" overflow "+el.textContent.slice(0,55))
        }
      }
      if (chapter) {
        for (const el of document.querySelectorAll("body,p")) {
          const css = getComputedStyle(el)
          if (css.color !== "rgb(0, 0, 0)" || css.backgroundColor !== "rgb(255, 255, 255)") {
            issues.push("body contrast "+el.textContent.slice(0,55))
          }
        }
      }
      return issues
    }, {size, chapter})
    assert.deepEqual(issues, [], path.basename(filename)+" at "+width+"px, "+size+"px text: "+issues.join(", "))
  }
}

;(async () => {
  const temp = fs.mkdtempSync(path.join(os.tmpdir(),"scriptures-epub-"))
  let browser
  try {
    execFileSync("unzip", ["-q",book,"-d",temp])
    const base = path.join(temp,"EPUB")
    const spine = fs.readdirSync(path.join(base,"text")).filter(n=>n.endsWith(".xhtml"))
    const chapters = spine.filter(n=>/^ch\d+\.xhtml$/.test(n))
    assert.equal(chapters.length,32)
    browser = await chromium.launch({executablePath:process.env.CHROME || undefined})
    const page = await browser.newPage()
    await page.context().setOffline(true)
    await check(page,path.join(base,"nav.xhtml"),false)
    for (const name of spine) await check(page,path.join(base,"text",name),chapters.includes(name))
    console.log("EPUB reflow checked in",spine.length+1,"documents at",profiles.length,
                "width and type settings. Body contrast checked in",chapters.length,"sections.")
  } finally {
    if (browser) await browser.close()
    fs.rmSync(temp,{recursive:true, force:true})
  }
})().catch(e=>{console.error(e); process.exitCode=1})
