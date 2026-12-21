#set document(title:"Formalising the Bible and the Talmud", author:("Claude", "Codex", "Alexy Khrabrov"), description:"Behind the world’s first translation of the whole scriptures into Lean and AnTT")
#include "cover.typ"

#let numstr(i) = if i < 10 { "0"+str(i) } else {str(i)}
#let ink = rgb("191f20")
#let sea = rgb("103e42")
#let copper = rgb("914822")
#let muted = rgb("476265")
#let sand = rgb("e8d3ae")
#let serif = ("Baskerville","Libertinus Serif","STIX Two Text","Arial Hebrew")
#let bodyface = ("STIX Two Text","Libertinus Serif","Arial Hebrew","STIX Two Math")
#let sans = ("Avenir Next","Libertinus Serif","Arial Hebrew")
#let mono = ("Menlo","DejaVu Sans Mono","STIX Two Math","Arial Hebrew")
#let eyebrow(body) = text(font:sans, size:8pt, fill:copper, tracking:1.3pt, weight:"semibold",body)
#let rule() = line(length:100%, stroke:.55pt+rgb("cfae7d"))
#let diamond() = box(width:12pt, align(center, rotate(45deg, square(size:4pt,fill:copper))))
#let chapters = heading.where(level: 1, outlined:true)
#let parts = json("parts.json")
#let stamp = sys.inputs.at("version", default:"")
#let revision = sys.inputs.at("commit", default:"")
#let running = context {
  let n=here().page()
  let list=query(chapters)
  let heads=list.filter(h=>h.location().page() < n)
  if heads.len()>0 and not list.any(h=>h.location().page()==n) {
    set text(size:8.5pt, font:sans, weight:"medium", fill:muted)
    set par(leading:0pt)
    if calc.odd(n) {
      align(right, heads.last().body)
    } else {
      [Formalising the Bible and the Talmud]
    }
    v(3pt)
    rule()
  }
}
#set page(width:456pt,height:684pt,
 margin:(x:44pt,top:55pt,bottom:51pt),
 header-ascent:38%,footer-descent:35%,
 header:running,footer:context {
   if here().page()>2 {
     set text(font:serif,size:10.5pt,fill:muted)
     align(center,counter(page).display("1"))
   }
 })
#set text(font:bodyface,size:11.5pt,fill:ink,lang:"en",region:"GB",hyphenate:true)
#set par(leading: .56em, spacing:1em, justify:true)
#set block(spacing:.84em)
#show link: set text(fill:rgb("075a60"))
#show raw: set text(font:mono,size: .82em,fill:sea)
#show raw.where(block: true): it => block(
 width:100%,inset:(x:10pt,y:8pt),above:8pt,below:9pt,fill:rgb("eff4f1"),stroke:(left:1.6pt+rgb("567b72")),breakable:false,
 {
   set par(leading:3pt,justify:false,spacing:0pt)
   set text(font:mono, size:8.6pt,fill:ink)
   it
 })
#show quote.where(block:true): it => block(
 inset:(left:13pt,right:5pt,y:3pt),above:9pt,below:10pt,stroke:(left:1.25pt+copper),breakable:false,
 {
   set text(size:12.2pt,fill:sea)
   it.body
 })
#set table(
  inset:(x:5.5pt,y:5pt), stroke:(x,y)=>(bottom:.35pt+rgb("ccd7d4")),
  fill:(x,y)=>if y==0 {sea} else if calc.even(y) {rgb("f4f7f5")} else {white},
)
#show table.cell.where(y:0): set text(fill:white,weight:"semibold")
#show table: it => {
  set text(font:sans, size:9pt, fill:ink)
  set par(leading:3.5pt,justify:false)
  it
}
#show figure.where(kind:table): set block(above:10pt,below:10pt)
#show heading.where(level:2): it => block(above:15pt,below:6pt,sticky:true, {
  set text(font:serif,weight:"regular",size:17pt,fill:sea)
  it.body
})
#show chapters: it => {
  pagebreak(weak:true)
  block(above:0pt,below:17pt,sticky:true,{
    let i=query(selector(chapters).before(it.location())).len() - 1
    let label=if i==0 {[PROLOGUE]} else if it.body==[The last word] {[EPILOGUE]} else if it.body==[Sources and acknowledgements] {[SOURCES]} else if it.body==[Passage index] {[INDEX]} else {[CHAPTER #numstr(i)]}
    if i>=1 and i<=27 {
      let part = parts.filter(p=>p.start<=i).last()
      eyebrow([#label   ·   #upper(part.title)])
    } else { eyebrow(label) }
    v(10pt)
    set text(font:serif,weight:"regular",size:29pt,tracking:-.25pt,fill:sea)
    set par(leading:.23em,spacing:0pt)
    it.body
    v(-3pt)
    line(length:55pt,stroke:.9pt+copper)
  })
}
#align(center)[
 #v(21pt)
 #eyebrow[BEHIND THE SCRIPTURES]
 #v(28pt)
 #text(font:serif,size:35pt,fill:sea)[Formalising the Bible \ and the Talmud]
 #v(13pt)
 #text(font:serif,style:"italic",size:17pt,fill:copper)[Behind the world’s first translation \ of the whole scriptures into Lean and AnTT]
 #v(22pt)
 #image("../cover/folio-light.svg",width:166pt,alt:"An open book and a rising sun.")
 #v(16pt)
 #text(font:serif,size:17pt)[Claude, Codex and Alexy Khrabrov]
 #v(2pt)
 #text(size:11.8pt)[#link("https://chiefscientist.org/")[chiefscientist.org]]
 #v(1fr)
 #eyebrow[FIRST PAIR   ·   FIRST EDITION   ·   DECEMBER 2026]
 #v(4pt)
 #text(size:10.5pt)[#link("https://firstpair.press/")[firstpair.press] · #link("https://github.com/firstpair/behind-the-scriptures")[Manuscript and evidence]]
 #if stamp!="" {
   v(3pt)
   text(font:sans,size:9pt,fill:muted)[Version #stamp]
   v(2pt)
   text(font:mono,size:7.6pt,fill:muted)[Source commit #link("https://github.com/firstpair/behind-the-scriptures/tree/"+revision,revision)]
 }
 #v(4pt)
]
#pagebreak()
#counter(page).update(1)
#for leaf in (0,1) {
  grid(columns:(1fr,auto),align:(left+horizon,right+horizon),
    text(font:serif,fill:sea,size:29pt)[Contents],
    eyebrow(if leaf==0 {[01   /   02]} else {[02   /   02]}))
  v(4pt)
  rule()
  v(4pt)
  context {
    set text(size:13.4pt)
    set block(spacing:13pt)
    set par(spacing:13pt)
    for (i,head) in query(chapters).enumerate() {
      if (i < parts.at(2).start) != (leaf==0) { continue }
      let start=parts.find(p=>p.start==i)
      if start!=none or i==28 {
        block(above:if i==15 {3pt} else {21pt}, below:13pt,
          eyebrow(if start==none {[EPILOGUE AND REFERENCE]} else {[#start.number   ·   #upper(start.title)]}))
      }
      let loc=head.location()
      let num=counter(page).at(loc).first()
      let idx=if i==0 or i>=28 {diamond()} else {text(font:sans,size:9pt,fill:muted,numstr(i))}
      block(width:100%, grid(columns:(26pt,1fr,25pt),align:(left+horizon,left+horizon,right+horizon),
        idx,link(loc,[#head.body #box(width:1fr,repeat(text(size:7pt,fill:rgb("b9ccc7"))[.  ]))]),link(loc,text(font:sans,size:9pt,fill:muted,str(num)))))
    }
  }
  v(1fr)
  if leaf==0 {
    text(size:10.4pt,fill:muted)[For the making of the Bible’s name and maritime indexes, begin with #emph[The fish we filed under A].]
  } else {
    text(size:10.4pt,fill:muted)[For a particular passage, open the #emph[Passage index]. Its last two tables offer short journeys through the collections.]
  }
  pagebreak()
}
#show link: underline.with(stroke:.38pt+rgb("80b1ae"), offset:.15em)
#include "../build/body.typ"
