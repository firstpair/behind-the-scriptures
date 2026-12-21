-- The titles stay verbatim in the EPUB navigation. Put the chapter number
-- and the part on their own line under the title in the reading order.
local dir = pandoc.path.directory(PANDOC_SCRIPT_FILE)
local file = assert(io.open(pandoc.path.join({dir, "parts.json"}), "r"))
local parts = pandoc.json.decode(file:read("*a"))
file:close()
local index = -1
-- The press imprint uses a single collective creator. Let Pandoc write the
-- matching role once so that every OPF refinement has an existing target.
function Meta(meta)
  if meta["firstpair-byline"] then
    meta.author = meta["firstpair-byline"]
    meta["firstpair-byline"] = nil
    return meta
  end
end

function Header(h)
  if h.level ~= 1 then return end
  index = index + 1
  if index < 1 or index > 28 then return end
  local part = parts[1]
  for _, p in ipairs(parts) do
    if p.start <= index then part = p end
  end
  local line = string.format("Chapter %02d · %s", index, part.title)
  return {h, pandoc.Div(pandoc.Plain(pandoc.Str(line)), pandoc.Attr("", {"edition-label"}))}
end

function Para(p)
  local hasHebrew = false
  for _, c in utf8.codes(pandoc.utils.stringify(p)) do
    if c >= 0x0590 and c < 0x0600 then
      hasHebrew = true
    elseif c ~= 0x20 and c ~= 0x22 and c ~= 0x27 then
      return
    end
  end
  if hasHebrew then
    return pandoc.Div({p}, pandoc.Attr("", {}, {lang="he", dir="rtl"}))
  end
end
