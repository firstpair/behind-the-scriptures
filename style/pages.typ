#let pagelink(dest, body) = context {
  let folio=counter(page).at(dest).first()
  link(dest,body + [~#text(size:8.1pt,fill:rgb("914822"))[(p.~#folio)]])
}
