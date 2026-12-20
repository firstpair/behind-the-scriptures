// An offline reading of twelve recorded trials. Each exit status comes from Lean.
function mountAttribution(place, trials, refresh = () => {}) {
  const panel = document.createElement("fieldset")
  panel.id = "attribution"
  panel.innerHTML = `<legend>Who made the objection?</legend>
  <p>The third word of Shevuot 34a:4 is <bdi lang="he" dir="rtl">רבה</bdi>.
  Try to get Lean to accept both proofs while giving the objection to Rava.
  Then see what it takes to credit Rabba.</p>
  <div class="credits">
    <span>Rava <bdi dir="rtl" lang="he">רבא בר עולא</bdi></span>
    <span>Rabba <bdi dir="rtl" lang="he">רבה בר עולא</bdi></span>
  </div>
  <label>Where shall we change the last letter?
    <select name="copy">
      <option value="original">Leave both copies alone</option>
      <option value="list">Change the long list alone</option>
      <option value="both">Change both copies</option>
    </select>
  </label>
  <div class="copies">
    <span>Long list <bdi lang="he" dir="rtl"></bdi></span>
    <span>Expected words <bdi lang="he" dir="rtl"></bdi></span>
  </div>
  <div class="owners">
    <label>Definition recognises
      <select name="definition"></select>
    </label>
    <label>Theorems ask for
      <select name="claims"></select>
    </label>
  </div>
  <output aria-live="polite" aria-atomic="true">
    <strong></strong><span class="machine"></span>
    <span class="editor"></span>
    <span class="number"></span>
  </output>
  <div class="turn">
    <button type="button" class="again">Reset</button>
    <button type="button" class="next">Next trial →</button>
  </div>
  <details><summary>About the experiment</summary>
  <p>All twelve files used the same catalogue in Lean 4.35.0.
  The browser looks up a recorded result. The editorial comparison uses
  the source word and the two entries above. It is a separate judgement.</p>
  <p>SHA-256 of the current Lean input</p><code></code></details>`
  place.after(panel)
  const get = sel => panel.querySelector(sel)
  const [copy, definition, claims] = panel.querySelectorAll("select")
  const rava = "rava-bar-ulla", rabba = "rabbah-bar-ulla"
  const labels = {[rava]: "Rava", [rabba]: "Rabba"}
  for (const select of [definition, claims]) {
    for (const id of [rava, rabba]) select.add(new Option(labels[id] + " bar Ulla", id))
  }
  let current = 0
  function render() {
    current = trials.findIndex(t => t.copy === copy.value &&
      t.definition === definition.value && t.claims === claims.value)
    const trial = trials[current]
    if (!trial) throw new Error("Missing trial")
    const letters = ["רבה בר עולא", "רבא בר עולא"]
    const [list, expected] = panel.querySelectorAll(".copies bdi")
    list.textContent = letters[Number(trial.copy !== "original")]
    expected.textContent = letters[Number(trial.copy === "both")]
    const namesAgree = trial.definition === trial.claims
    const copiesAgree = trial.copy !== "list"
    const accepted = trial.exit === 0
    const accurate = trial.copy === "original" && trial.claims === rabba && trial.definition === rabba
    panel.dataset.decision = accepted ? (accurate ? "match" : "review") : "failed"
    get("output strong").textContent = accepted ? "Lean accepted both proofs." : "Both proofs failed."
    const why = []
    if (!copiesAgree) why.push("The two Hebrew copies differ.")
    if (!namesAgree) why.push("The definition recognises a different man from the one claimed.")
    if (accepted) why.push("The two copies agree and the two keys agree.")
    else why.push("Lean reported errors on lines " + trial.errors.map(e => e.line).join(" and ") + ".")
    get(".machine").textContent = why.join(" ")
    const notes = []
    if (trial.copy !== "original") notes.push("The list has changed the source word.")
    if (trial.claims === rava) notes.push("The source gives the objection to Rabba. The two theorems credit Rava.")
    if (trial.claims === rabba && trial.definition !== rabba)
      notes.push("The claims credit Rabba in line with the source. The definition needs a correction.")
    if (accurate) notes.push("This is the reading we kept. Both keys name Rabba and the words are intact.")
    get(".editor").textContent = notes.join(" ")
    get(".number").textContent = "Recorded trial " + (current + 1) + " of " + trials.length
    get("code").textContent = trial.sha256
    refresh()
  }
  function choose(n) {
    const t = trials[n]
    copy.value = t.copy
    definition.value = t.definition
    claims.value = t.claims
    render()
  }
  panel.addEventListener("change", render)
  get(".next").addEventListener("click", () => choose((current + 1) % trials.length))
  get(".again").addEventListener("click", () => choose(3))
  get("details").addEventListener("toggle", refresh)
  choose(3)
}
