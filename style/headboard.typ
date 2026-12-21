// First Pair supplies the title, byline and buttons over a centred crop.
// Keep the middle of the plate dark and the engraving to the right.
#set page(width: 756pt, height: 270pt, margin: 0pt, fill: rgb("102e33"))
#let item(x, y, body) = place(top + left, dx:x, dy:y, body)
#for r in (108, 113, 123, 136, 154, 178, 210, 252, 302, 368) {
  item((529 - r)*1pt, (113 - r)*1pt,
    circle(radius:r*1pt, stroke:.25pt+rgb("e9bc7728")))
}
#for x in range(66) {
  let dx = calc.rem(x * 137 + 44, 726)
  let dy = calc.rem(x * 93 + x*x * 11, 246)
  if calc.pow(dx - 514, 2) + calc.pow(dy - 101, 2) > 10000 {
    item((15+dx)*1pt, (12+dy)*1pt, circle(radius:.4pt,fill:rgb("f5d29150")))
  }
}
#item(4pt, 4pt, rect(width:748pt, height:262pt, stroke:.55pt+rgb("e9bc77")))
#item(6pt, 6pt, rect(width:744pt, height:258pt, stroke:.25pt+rgb("e9bc77")))
#item(444pt, 69pt, image("../cover/folio.svg",width:170pt,alt:"An open book, a rising sun and a star."))
// Leave the gold legible as a watermark where the tablet crop meets the text.
#item(444pt, 69pt, rect(width:170pt,height:89pt,fill:rgb("102e3394")))
