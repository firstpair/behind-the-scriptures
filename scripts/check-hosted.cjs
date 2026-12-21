// Exercise the same reader proxy as the public library. No uploads or credentials.
const assert = require("node:assert/strict")
const fs = require("node:fs")
const path = require("node:path")
const http = require("node:http")
const { pathToFileURL } = require("node:url")
const { chromium } = require("playwright")
const root = path.resolve(__dirname, "..")
const stem = "behind-the-scriptures"
const home = "/read/" + stem + "/"
const dist = path.resolve(process.env.BOOK_DIST || path.join(root, "dist"))
const library = path.resolve(process.env.FIRSTPAIR_ROOT || path.join(root, "../firstpair"))

async function localProxy() {
  const pages = path.join(dist, stem + "-chapters")
  const {readerBooks} = await import(pathToFileURL(path.join(library, "reader-map.mjs")))
  readerBooks.push({
    slug:stem, htmlSource:"https://example.org/book.html",
    htmlChaptersSource:"https://example.org/chapters/index.html",
    htmlChaptersBase:"https://example.org/chapters"
  })
  const {default:reader} = await import(pathToFileURL(path.join(library,"api/reader.mjs")))
  readerBooks.pop()
  const savedFetch = global.fetch
  global.fetch = async url => {
    const parsed = new URL(url)
    assert.equal(parsed.origin, "https://example.org")
    const file = parsed.pathname==="/book.html" ? path.join(dist,stem+".html") :
                 path.join(pages,path.basename(parsed.pathname))
    return new Response(fs.readFileSync(file),{headers:{"content-type":"text/html; charset=utf-8"}})
  }
  const server = http.createServer((req,res)=>{
    if(!req.url.startsWith(home)) {res.writeHead(204);res.end();return}
    reader(req,res).catch(e=>{console.error(e);res.writeHead(500);res.end()})
  })
  await new Promise(r=>server.listen(0,"127.0.0.1",r))
  return {origin:"http://127.0.0.1:"+server.address().port,close(){server.close();global.fetch=savedFetch}}
}

async function check() {
  const host = process.argv.includes("--live") ? {origin:"https://firstpair.org",close(){}} : await localProxy()
  const browser = await chromium.launch({executablePath:process.env.CHROME || undefined})
  const start = host.origin+home
  const pages = start+"chapters/"
  const headings = fs.readdirSync(path.join(root,"book")).filter(f=>f.endsWith(".md")).sort()
    .map(f=>fs.readFileSync(path.join(root,"book",f),"utf8").split("\n")[0].slice(2))
  try {
    for (const width of [1440,790,320]) {
      const page = await browser.newPage({viewport:{width,height:900}})
      page.setDefaultTimeout(12000)
      const errors = []
      page.on("pageerror", e=>errors.push(e.message))
      page.on("console", m=>{if(m.type()==="error")errors.push(m.text())})
      async function visit(url, n) {
        const response = await page.goto(url,{waitUntil:"load",timeout:45000})
        assert.ok(response.ok(),response.status()+" "+url)
        const policy=response.headers()["content-security-policy"]
        assert.match(policy,/script-src 'self' 'sha256-[\w+/]+=+'/)
        assert.equal(await page.locator("a.firstpair-library-link").count(),1)
        assert.equal(await page.locator("a.firstpair-library-link").getAttribute("href"),"/")
        assert.equal(await page.locator("nav a[data-chapter]").count(),headings.length)
        if(n) {
          assert.equal(await page.locator(".level1 h1").textContent(),headings[n-1])
          assert.equal(await page.locator("#rail a[aria-current]").getAttribute("data-chapter"),
                       await page.locator(".level1").getAttribute("id"))
        }
        assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width,url)
        assert.deepEqual(errors,[],url+": "+errors.join(" "))
      }
      await visit(start)
      await page.screenshot({path:path.join(root,"build","host-"+width+".png")})
      assert.equal(await page.locator(".exercise, #attribution").count(),5)
      const separated=await page.evaluate(()=>{
        const rect = s=>document.querySelector(s).getBoundingClientRect()
        const back=rect(".firstpair-library-link")
        for (const el of ["#toggle","#rail .title","#larger","#current"]) {
          const r=rect(el)
          if(r.width && getComputedStyle(document.querySelector(el)).visibility==="visible" &&
             r.top<back.bottom && r.left<back.right && r.right>back.left && r.bottom>back.top) return false
        }
        return true
      })
      assert.ok(separated,"Library control covers the book at "+width)
      await visit(pages)
      if(width<=930) await page.locator("#toggle").click()
      await page.locator("#rail nav a").filter({hasText:"The objection with two owners"}).click()
      await page.locator("#attribution").waitFor()
      await page.locator("#attribution .next").click()
      assert.equal(await page.locator("#attribution").getAttribute("data-decision"),"failed")
      await page.locator(".level1>.next a").click()
      await page.getByRole("heading",{name:"The second Joḥanan",exact:true}).waitFor()
      const count = process.argv.includes("--live") || width===790 ? [8,15,18,26,27,28,29,32] : headings.map((_,i)=>i+1)
      for (const n of count) {
        await visit(pages+"chapter-"+String(n).padStart(3,"0")+".html",n)
        const expected = {8:".frogs",15:".crossings",18:"#attribution",26:".lions",29:"#the-pencil .exercise"}[n]
        if(expected) assert.equal(await page.locator(expected).count(),1,expected)
      }
      await page.locator(".level1 a").filter({hasText:"Two lists and two Calebs"}).click()
      await page.locator("#two-ways-of-being-whole").waitFor()
      assert.ok(page.url().endsWith("#two-ways-of-being-whole"))
      assert.deepEqual(errors,[])
      console.log(width,"Verified library navigation, section links and all five exercises in both readers.")
      await page.close()
    }
  } finally {
    await browser.close()
    host.close()
  }
}
check().catch(e=>{console.error(e);process.exitCode=1})
