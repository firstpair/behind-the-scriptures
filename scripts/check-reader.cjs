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
      assert.equal(await page.locator("#rail .part").count(),5)
      const owners=page.locator("#attribution")
      assert.equal(await owners.count(),1)
      assert.equal(await owners.getAttribute("data-decision"),"match")
      const trials=JSON.parse(fs.readFileSync(path.join(root,"evidence/attribution.json"),"utf8")).trials
      for (const [i,trial] of trials.entries()) {
        for (const field of ["copy","definition","claims"]) {
          await owners.locator('select[name="'+field+'"]').selectOption(trial[field])
        }
        assert.equal(await owners.locator("code").textContent(),trial.sha256)
        assert.equal(await owners.getAttribute("data-decision"),trial.exit!==0?"failed":i===3?"match":"review")
        assert.ok(await owners.evaluate(p=>p.scrollWidth<=p.clientWidth+1))
      }
      await owners.locator(".again").click()
      await page.evaluate(()=>scrollTo(0,0))
      assert.equal(await page.locator("#front img").evaluate(img=>img.naturalWidth),1520)
      assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width)
      assert.equal(await page.evaluate(()=>[...document.querySelectorAll("a[href^='#']")].every(a=>document.getElementById(decodeURIComponent(a.hash.slice(1))))),true)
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
      const lab = page.locator("#crossings")
      assert.equal(await lab.count(),1)
      const scope = lab.locator(".scope select")
      const separate = lab.locator("input")
      const pairs = lab.locator(".turn select")
      const pairCount = async n => assert.equal(await pairs.locator("option").count(), n)
      await lab.evaluate(e=>e.scrollIntoView({block:"center"}))
      const inspect = async (title, count, addresses) => {
        await lab.getByRole("button",{name:title,exact:true}).click()
        await pairCount(count)
        assert.deepEqual(await lab.locator(".passages b").allTextContents(),addresses)
        assert.equal(await lab.locator("[dir=rtl][lang=he]").count(),2)
        assert.match(await lab.locator("output").textContent(),new RegExp("of "+count+" "))
      }
      await inspect("Fish",192,["Numbers 11:5","Proverbs 30:20"])
      await lab.locator("summary").first().click()
      assert.equal(await lab.locator("details[open] li").count(),2)
      await lab.evaluate(e=>e.scrollIntoView({block:"start"}))
      await page.screenshot({path:path.join(root,"build","fish-"+width+".png")})
      await separate.check()
      await pairCount(113)
      assert.match(await lab.locator("output").textContent(),/Numbers 11:5/)
      await inspect("Mast",192,["Ezekiel 27:5","Ruth 1:13"])
      assert.equal(await lab.locator("[lang=he]").first().textContent(),"ארז מלבנון לקחו לעשות")
      await inspect("Flood",192,["Genesis 7:22","Esther 7:10"])
      await inspect("River",23,["Ezekiel 47:5","Isaiah 33:21"])
      const firstQuote = await lab.locator("[lang=he]").last().textContent()
      await lab.getByRole("button",{name:"Next pair"}).click()
      assert.deepEqual(await lab.locator(".passages b").allTextContents(),["Ezekiel 47:5","Isaiah 33:21"])
      assert.notEqual(await lab.locator("[lang=he]").last().textContent(),firstQuote)
      await lab.getByRole("button",{name:"Previous pair"}).click()
      assert.equal(await lab.locator("[lang=he]").last().textContent(),firstQuote)
      await separate.check()
      await pairCount(6)
      await inspect("Jonah",23,["Jonah 2:3","Psalm 39:3"])
      assert.equal(await lab.locator(".passages a").last().textContent(),"Hebrew Psalm 40:3")
      await scope.selectOption("new")
      await pairCount(7)
      await separate.check()
      await pairCount(2)
      await separate.uncheck()
      await pairs.selectOption("0")
      await lab.getByRole("button",{name:"Previous pair"}).click()
      assert.equal(await pairs.inputValue(),"6")
      await lab.getByRole("button",{name:"Next pair"}).click()
      assert.equal(await pairs.inputValue(),"0")
      await lab.getByRole("button",{name:"Next pair"}).focus()
      await page.keyboard.press("Enter")
      assert.equal(await pairs.inputValue(),"1")
      // Test every Hebrew window, English text, supporting reading and source URL offline.
      const inventory = await page.evaluate(()=>{
        const d=JSON.parse(document.getElementById("crossing-data").textContent)
        const lab=document.getElementById("crossings")
        const all=(sel,node=lab)=>[...node.querySelectorAll(sel)]
        const scope=lab.querySelector(".scope select"), menu=lab.querySelector(".turn select")
        const pick=(select,i)=>{
          select.selectedIndex=i
          select.dispatchEvent(new Event("change"))
        }
        let total=0, proofs=0
        for(const [index,name] of ["water","episode"].entries()) {
          pick(scope,index)
          const available=d.pairs.filter(p=>p.index===name)
          if(available.length!==menu.length) throw Error("Incorrect list length")
          for(let i=0;i<menu.length;i++) {
            pick(menu,i)
            const links=all(".passages a")
            const found=available.findIndex(p=>[p.inside,p.outside].every((c,j)=>
              links[j].href.endsWith("/"+d.bible+"/Quotations.lean#L"+d.citations[c].line)))
            if(found===-1) throw Error("No unique pair for "+i)
            const [pair]=available.splice(found,1)
            const ends=[pair.inside,pair.outside].map(k=>d.citations[k])
            const texts=all(".passages div")
            for(let j=0;j<2;j++) {
              const [en,he]=all("p",texts[j])
              if(en.textContent!==d.verses[ends[j].refs[0]].text || he.textContent!==ends[j].words)
                throw Error("Verse differs from the evidence")
            }
            const shared=Object.entries(pair.via)
            const details=all("details")
            if(shared.length!==details.length) throw Error("Missing proof")
            for(const [k,block] of details.entries()) {
              block.open=true
              const [proof, sides]=shared[k]
              if("Talmud."+block.querySelector("summary code").textContent!==proof ||
                 !block.querySelector("a").href.endsWith("/"+d.talmud+"/VerifiedTalmud/"+proof.split(".")[1]+".lean"))
                throw Error("Wrong Talmud link")
              const names=sides.flat(), links=all("li a",block)
              if(links.length!==names.length || links.some((link,k)=>link.title!==names[k] ||
                link.textContent!==d.readings[names[k]].title ||
                !link.href.endsWith("/"+d.bible+"/"+d.readings[names[k]].path))) throw Error("Wrong reading")
              proofs++
            }
            if(document.documentElement.scrollWidth>innerWidth || lab.scrollWidth>lab.clientWidth+1)
              throw Error("Overflow "+name+" "+i)
            total++
          }
        }
        return [total,proofs]
      })
      assert.deepEqual(inventory,[215,259])
      await inspect("Fish",192,["Numbers 11:5","Proverbs 30:20"])
      await lab.locator("summary").first().click()
      for(let n=0;n<5;n++)await page.locator("#larger").click()
      assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth),width)
      for(let n=0;n<5;n++)await page.locator("#smaller").click()
      assert.deepEqual(net,[])
      assert.deepEqual(errors,[])
      await page.close()
      console.log("Passed at",width)
    }
  } finally { await browser.close() }
})().catch(e=>{console.error(e);process.exitCode=1})
