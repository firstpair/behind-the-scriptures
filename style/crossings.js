// Browse the two recorded Lean searches. No source text is fetched at run time.
function mountCrossings(place, data, refresh) {
  const panel = document.createElement("fieldset")
  panel.className = "exercise crossings"
  panel.id = "crossings"
  panel.innerHTML = `
    <legend>Follow a quotation</legend>
    <div class="starts" aria-label="Examples in the book" role="group"></div>
    <label class="scope">Draw the line around
      <select>
        <option value="water">All water verses</option>
        <option value="episode">The ninety stories</option>
        <option value="new">Stories · seven new pairs</option>
      </select>
    </label>
    <label class="different">
      <input type="checkbox"> Only pairs with separate Bible arguments
    </label>
    <div class="turn">
      <button type="button" aria-label="Previous pair">←</button>
      <select aria-label="Choose a quotation pair"></select>
      <button type="button" aria-label="Next pair">→</button>
    </div>
    <output aria-live="polite" aria-atomic="true"></output>
    <div class="passages"></div>
    <div class="source"></div>`
  place.after(panel)
  const scope = panel.querySelector(".scope select")
  const separate = panel.querySelector(".different input")
  const choices = panel.querySelector(".turn select")
  const [previous, next] = panel.querySelectorAll(".turn button")
  const output = panel.querySelector("output")
  const passages = panel.querySelector(".passages")
  const trace = panel.querySelector(".source")
  const books = {
    Gen:"Genesis", Exo:"Exodus", Lev:"Leviticus", Num:"Numbers", Deu:"Deuteronomy",
    Jos:"Joshua", Jdg:"Judges", Rut:"Ruth", "1Sa":"1 Samuel", "2Sa":"2 Samuel",
    "1Ki":"1 Kings", "2Ki":"2 Kings", "1Ch":"1 Chronicles", Neh:"Nehemiah",
    Est:"Esther", Job:"Job", Psa:"Psalm", Pro:"Proverbs", Ecc:"Ecclesiastes",
    Sng:"Song of Songs", Isa:"Isaiah", Jer:"Jeremiah", Lam:"Lamentations",
    Ezk:"Ezekiel", Dan:"Daniel", Hos:"Hosea", Amo:"Amos", Jon:"Jonah",
    Mic:"Micah", Hab:"Habakkuk", Zep:"Zephaniah", Zec:"Zechariah", Mal:"Malachi"
  }
  const address = (r, short = false) => {
    const [b,c,v] = r.split(".")
    return (short ? b : books[b] || b) + " " + c + ":" + v
  }
  const element = (tag, text, href) => {
    const el = document.createElement(tag)
    el.textContent = text
    if (href) el.href = href
    return el
  }
  const bible = "https://github.com/firstpair/verifiedbible/blob/" + data.bible + "/"
  const talmud = "https://github.com/firstpair/verifiedtalmud/blob/" + data.talmud + "/VerifiedTalmud/"
  const quote = name => data.citations[name]
  const ref = name => quote(name).refs[0]
  const sameReading = ([a,b]) => a.some(name => b.includes(name))
  const order = new Map(Object.keys(books).map((k,i) => [k,i]))
  const rank = name => {
    const [book,c,v] = ref(name).split(".")
    return order.get(book)*1000000 + Number(c)*1000 + Number(v)
  }
  const all = [...data.pairs].sort((a,b) => rank(a.inside)-rank(b.inside) ||
    rank(a.outside)-rank(b.outside) || quote(a.inside).line-quote(b.inside).line ||
    quote(a.outside).line-quote(b.outside).line)
  const examples = [
    ["Fish","water","Num.11.5","Pro.30.20"],
    ["Mast","water","Ezk.27.5","Rut.1.13"],
    ["Flood","water","Gen.7.22","Est.7.10"],
    ["River","episode","Ezk.47.5","Isa.33.21"],
    ["Jonah","episode","Jon.2.3","Psa.39.3"]
  ]
  let visible = []
  const verse = (label, name) => {
    const c = quote(name)
    const r = ref(name)
    const box = document.createElement("div")
    const words = element("p", c.words)
    words.dir = "rtl"
    words.lang = "he"
    const source = element("a", "Hebrew " + address(c.hebrew), bible+"Quotations.lean#L"+c.line)
    source.title = "Open the quotation check in Lean"
    const topics = data.verses[r].topics.filter(t => t !== "Story passages")
    box.append(element("span",label), element("b",address(r)), element("p",data.verses[r].text),
      words, source, element("small",topics.length ? topics.join(" · ") : "No water subject"))
    return box
  }
  const argumentsFor = names => {
    const list = document.createElement("ul")
    for (const name of names) {
      const row = data.readings[name]
      const link = element("a",row.title,bible+row.path)
      link.title = name
      const li = document.createElement("li")
      li.append(link)
      list.append(li)
    }
    return list
  }
  function show() {
    const i = choices.selectedIndex
    const p = visible[i]
    const titles = [p.inside,p.outside].map(name=>address(ref(name)))
    output.textContent = "Pair " + (i+1) + " of " + visible.length + " · " + titles.join(" and ")
    const mark = scope.value === "water" ? "water index" : "stories"
    passages.replaceChildren(verse("Inside the "+mark,p.inside),verse("Outside the "+mark,p.outside))
    trace.replaceChildren(element("b",quote(p.inside).page))
    for (const [name,sides] of Object.entries(p.via)) {
      const proof = document.createElement("details")
      const label = document.createElement("summary")
      const id = name.slice("Talmud.".length)
      const link = element("a","Open the Talmud discussion in Lean",talmud+id.split(".")[0]+".lean")
      label.append(element("code",id))
      proof.append(label,link,element("p",sameReading(sides) ?
        "At least one Bible argument occurs on both sides." : "The two sides use separate Bible arguments."))
      sides.forEach((names,k)=>proof.append(element("b",titles[k]),argumentsFor(names)))
      trace.append(proof)
    }
    trace.querySelector("b").append(" · " + (Object.keys(p.via).length === 1 ?
      "One shared proof" : "Two shared proofs"))
    refresh()
  }
  const select = i => {
    choices.selectedIndex = (i + visible.length) % visible.length
    show()
  }
  function update(example) {
    let current = visible[choices.selectedIndex]
    if (example) {
      const [,index,a,b] = example
      current = all.find(p=>p.index===index && ref(p.inside)===a && ref(p.outside)===b)
      scope.value = index
      separate.checked = false
    }
    const water = scope.value === "water"
    visible = all.filter(p => p.index === (water ? "water" : "episode") &&
      (scope.value !== "new" || data.verses[ref(p.outside)].topics.length > 0) &&
      (!separate.checked || !Object.values(p.via).some(sameReading)))
    const same = p => current && current.inside === p.inside && current.outside === p.outside
    choices.replaceChildren(...visible.map((p,i) => {
      const words = [p.inside,p.outside].map(n=>address(ref(n),true))
      const option = new Option((i+1)+". "+words.join(" ↔ "), String(i))
      option.title = quote(p.inside).page
      return option
    }))
    select(Math.max(0,visible.findIndex(same)))
  }
  for (const example of examples) {
    const button = element("button",example[0])
    button.type = "button"
    button.onclick = () => update(example)
    panel.querySelector(".starts").append(button)
  }
  scope.onchange = separate.onchange = () => update()
  choices.onchange = show
  previous.onclick = () => select(choices.selectedIndex-1)
  next.onclick = () => select(choices.selectedIndex+1)
  update(examples[0])
}
