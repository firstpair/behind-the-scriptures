(() => {
  const get = id => document.getElementById(id)
  const rail = get("rail"), toggle = get("toggle"), back = get("backdrop")
  const chapters = [...document.querySelectorAll(".level1")]
  const allLinks = [...rail.querySelectorAll("nav a")]
  const links = chapters.map(s=>allLinks.find(a=>a.dataset.chapter===s.id))
  const menu = on => {
    document.body.classList.toggle("open", on)
    toggle.setAttribute("aria-expanded", String(on))
    document.querySelector("main").inert = on
    if (on) (rail.querySelector("[aria-current]") || allLinks[0]).focus()
    else toggle.focus({preventScroll:true})
  }
  toggle.onclick = () => menu(true)
  back.onclick = () => menu(false)
  rail.addEventListener("click", ev => {
    if (ev.target.closest("a") && document.body.classList.contains("open")) menu(false)
  })
  document.addEventListener("keydown", ev => {
    if (ev.key === "Escape" && document.body.classList.contains("open")) menu(false)
  })
  const narrow = matchMedia("(max-width:930px)")
  narrow.addEventListener("change", () => {
    if (document.body.classList.contains("open")) menu(false)
  })
  let size = 0
  function setSize(step) {
    size = Math.max(-3, Math.min(5, size + step))
    document.documentElement.style.fontSize = (100 + 7 * size) + "%"
    get("smaller").disabled = size === -3
    get("larger").disabled = size === 5
    render()
  }
  get("smaller").onclick = () => setSize(-1)
  get("larger").onclick = () => setSize(1)
  let last = null, pending = false
  function render() {
    pending = false
    const total = Math.max(1,document.documentElement.scrollHeight-innerHeight)
    get("progress").style.transform = "scaleX("+Math.min(1, Math.max(0, scrollY/total))+")"
    let i = chapters.findLastIndex(s => s.getBoundingClientRect().top <= 120)
    if (scrollY >= total - 2) i = chapters.length - 1
    if (last === i) return
    last = i
    links.forEach(a => a.removeAttribute("aria-current"))
    get("current").textContent = i < 0 ? "Formalising the Bible and the Talmud" : chapters[i].querySelector("h1").textContent
    if (i < 0) return
    links[i].setAttribute("aria-current","location")
    const r=links[i].getBoundingClientRect(), nav=links[i].parentElement
    const box=nav.getBoundingClientRect()
    if (r.bottom>box.bottom || r.top<box.top) nav.scrollTop += r.top-box.top-box.height*.35
  }
  const refresh = () => {
    if (!pending) requestAnimationFrame(render)
    pending = true
  }
  addEventListener("scroll",refresh,{passive:true})
  addEventListener("resize",refresh)
  addEventListener("load",refresh)
  const place = document.querySelector('#try-the-two-searches a[href$="/evidence/crossings.json"]')
  if (place) mountCrossings(place.closest("p"), JSON.parse(get("crossing-data").textContent), refresh)
  const owners = document.querySelector('#a-trial-with-twelve-outcomes a[href$="/evidence/attribution.html"]')
  if (owners) mountAttribution(owners.closest("p"), JSON.parse(get("attribution-data").textContent), refresh)
  const lions = document.querySelector('#three-words-in-the-gap a[href$="/evidence/esther.json"]')
  if (lions) {
    const estherTrials = JSON.parse(get("esther-data").textContent)
    const panel = document.createElement("fieldset")
    panel.className = "exercise lions"
    panel.innerHTML = `
      <legend>Which lion can we change?</legend>
      <div class="intro">Choose a trial to see its recorded result.</div>
      <div class="trials"></div>
      <dl>
        <dt>Comment</dt><dd>Esther meant <b></b>.</dd>
        <dt>Narrative</dt><dd>She went back and called him a <b></b>.</dd>
        <dt>Quotation</dt><dd>Save me from the mouth of a <b></b>.</dd>
        <dt>Extra test</dt><dd></dd>
      </dl>
      <output aria-live="polite" aria-atomic="true"></output>`
    const titles = ["Original", "Other name", "First lion", "Second lion", "Add a test", "Retest first lion"]
    const fields = [...panel.querySelectorAll("dd b")]
    const out=panel.querySelector("output")
    const show = item => {
      const {trial,extra_test,Quotations_accepted:passed} = item
      const changes = [trial==="comment", trial==="narrative" || trial==="changed_turn", trial==="quotation"]
      const normal = ["Haman","lion","lion"]
      fields.forEach((field,i) => {
        field.textContent = changes[i] ? ["Ahasuerus","dog","dog"][i] : normal[i]
        field.classList.toggle("edited",changes[i])
      })
      panel.querySelector("dd:last-child").textContent = extra_test ?
        "Check the three words of the retraction." : "No extra test."
      out.classList.toggle("refused",!passed)
      if (passed) {
        const n=Object.keys(item.report_sha256).length
        let note = ""
        if (trial==="comment") note=" The export and every report are identical to the original."
        if (trial==="narrative") note=" All five reports changed. The first lion lies between the samples."
        if (trial==="with_turn") note=" We can now check the sentence between the quotations."
        out.textContent = n+" proofs passed. Each AnTT kernel checked "+
          item.items_per_kernel.toLocaleString("en-GB")+" items."+note
      } else {
        out.textContent = (extra_test ?
          "Lean found the new proposition false. The narrator now says dog." :
          "Lean rejected both directions of the comparison. The two quotations no longer agree.")+
          " The run stopped before translation."
      }
      refresh()
    }
    estherTrials.forEach((item,i) => {
      const label = document.createElement("label")
      const input = document.createElement("input")
      input.type = "radio"
      input.name = "esther-trial"
      input.value = item.trial
      input.checked = i===0
      input.addEventListener("change",()=>show(item))
      label.append(input,titles[i])
      panel.querySelector(".trials").append(label)
    })
    lions.closest("p").after(panel)
    show(estherTrials[0])
  }
  const frogProof = document.querySelector("#an-exception-for-the-river pre")
  if (frogProof) {
    const panel = document.createElement("fieldset")
    panel.className = "exercise frogs"
    panel.innerHTML = `
      <legend>Where are the frogs?</legend>
      <div class="switches">
        <label><input type="checkbox"><span>Houses</span></label>
        <label><input type="checkbox"><span>People</span></label>
        <label><input type="checkbox" checked><span>Channel</span></label>
      </div>
      <div class="windows" aria-live="polite" aria-atomic="true">
        <div>Houses or people<b></b></div>
        <div>Anywhere<b></b></div>
      </div>
      <output aria-live="polite"></output>
    `
    frogProof.previousElementSibling.before(panel)
    const switches = [...panel.querySelectorAll("input")]
    const windows = [...panel.querySelectorAll(".windows b")]
    const change = () => {
      const [houses, people, channel] = switches.map(s => s.checked)
      const local = houses || people
      const anywhere = local || channel
      windows[0].textContent = local ? "Yes" : "No"
      windows[1].textContent = anywhere ? "Yes" : "No"
      const clue = local
        ? "Six settings give these answers. Try changing only the channel."
        : channel
          ? "Only one setting works. The frogs must be in the river."
          : "Only one setting works. All three lamps must be out."
      panel.querySelector("output").textContent = clue
      refresh()
    }
    panel.addEventListener("change", change)
    change()
  }
  const pencil = document.querySelector("#the-pencil table")
  if (pencil) {
    const cells = [...pencil.tBodies[0].rows].slice(1).map((r,i) => r.cells[i+1])
    const panel = document.createElement("div")
    panel.className = "exercise"
    panel.innerHTML = '<label><input type="checkbox"> Count the tick at the deadline as on time</label><output aria-live="polite"></output>'
    pencil.parentElement.after(panel)
    const change = () => {
      const on = panel.querySelector("input").checked
      cells.forEach(cell => {
        cell.textContent = on ? "yes" : "—"
        cell.classList.toggle("changed",on)
      })
      panel.querySelector("output").textContent = on ?
        "Three answers change. Moving a mark right still works. At tick six the midnight rule now accepts the reading." :
        "The Lean model excludes the deadline. At tick six only the dawn rule accepts the reading."
      refresh()
    }
    panel.addEventListener("change",change)
    change()
  }
  render()
})()
