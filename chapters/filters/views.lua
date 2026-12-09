-- views.lua: the small amount of markup the decks need beyond stock Quarto.
--
--  1. Inline SVG diagrams.   ![alt](diagrams/07/x.svg){.diagram}
--     is replaced by the SVG source itself, so its text uses the page's
--     webfont (an <img> cannot), stays selectable, and scales crisply.
--     The alt text becomes the accessible name (role="img" + <title>).
--  2. One source, two views.
--       ::: {.prose}      connected textbook prose. Book view: body text.
--                         Slide view: speaker notes for that slide.
--  3. Box titles: `### Title` as the first line of a .box becomes a styled
--     title (announced as a level-3 heading) rather than a real heading.
--  4. Part dividers (# headings) get their navy slide background.
--       {.slide-only}     (div or span) dropped from the book view.
--       {.book-only}      (div or span) dropped from the slide view, without
--                         becoming notes (figures, long tables, asides).

local function read(path)
  local f = io.open(path, "r")
  if not f then return nil end
  local s = f:read("a")
  f:close()
  return s
end

local n = 0
local is_slides = quarto.doc.is_format("revealjs")

local function inline_svg(img)
  if not img.classes:includes("diagram") then return nil end
  if not img.src:match("%.svg$") then return nil end
  local svg = read(img.src)
  if not svg then
    io.stderr:write("views.lua: missing diagram " .. img.src .. " (run scripts/build-diagrams.py)\n")
    return nil
  end
  n = n + 1
  local alt = pandoc.utils.stringify(img.caption)
  if alt == "" then alt = img.attributes["fig-alt"] or "" end
  if alt == "" or alt:match("TODO") then
    io.stderr:write("views.lua: diagram without alt text: " .. img.src .. "\n")
  end
  svg = svg:gsub("<%?xml.-%?>", ""):gsub("<!DOCTYPE.->", ""):gsub("<!%-%-.-%-%->", "")
  -- ids must be unique per page once several SVGs share one document
  local p = "d" .. n .. "-"
  svg = svg:gsub('id="([^"]+)"', 'id="' .. p .. '%1"')
           :gsub('url%(#([^)]+)%)', 'url(#' .. p .. '%1)')
           :gsub('xlink:href="#([^"]+)"', 'xlink:href="#' .. p .. '%1"')
           :gsub(' href="#([^"]+)"', ' href="#' .. p .. '%1"')
  local esc = alt:gsub("&", "&amp;"):gsub("<", "&lt;"):gsub('"', "&quot;")
  -- drop fixed pt sizes so CSS controls the rendered size; keep the viewBox
  svg = svg:gsub("<svg([^>]-)>", function(attrs)
    attrs = attrs:gsub('%s+width="[^"]*"', ""):gsub('%s+height="[^"]*"', "")
    return '<svg' .. attrs .. ' role="img" aria-label="' .. esc .. '"><title>' .. esc .. '</title>'
  end, 1)
  local cls = "diagram"
  for _, c in ipairs(img.classes) do
    if c ~= "diagram" then cls = cls .. " " .. c end
  end
  local style = ""
  if img.attributes["width"] then style = ' style="width:' .. img.attributes["width"] .. '"' end
  return pandoc.RawInline("html", '<span class="' .. cls .. '"' .. style .. '>' .. svg .. '</span>')
end

-- Box titles are written as `### Title` inside the box. They must not reach
-- the writer as real headings: pandoc wraps every heading in a <section>, and
-- reveal.js treats a nested <section> as a vertical sub-slide.
local function box_title(div)
  if not div.classes:includes("box") then return nil end
  local first = div.content[1]
  if first and first.t == "Header" then
    div.content[1] = pandoc.Div({ pandoc.Plain(first.content) },
      pandoc.Attr("", { "box-title" }, { role = "heading", ["aria-level"] = "3" }))
    return div
  end
  return nil
end

-- Part dividers (# headings) get the navy background in the slide view.
local function part(h)
  if is_slides and h.level == 1 then
    h.attributes["background-color"] = "#1E3A5F"
    return h
  end
  return nil
end

local function view(el)
  if el.classes:includes("slide-only") and not is_slides then return {} end
  if el.classes:includes("book-only") and is_slides then return {} end
  if el.t == "Div" and el.classes:includes("prose") and is_slides then
    el.classes = pandoc.List({ "notes" })
    return el
  end
  if el.t == "Div" then return box_title(el) end
  return nil
end

-- Prose placed before the first heading is the chapter's opening paragraph in
-- the book. A deck has no slide to hang it on as notes, so it is dropped there.
local function lead_in(doc)
  if not is_slides then return nil end
  local out, seen = pandoc.List(), false
  for _, b in ipairs(doc.blocks) do
    if b.t == "Header" then seen = true end
    if seen or not (b.t == "Div" and b.classes:includes("prose")) then out:insert(b) end
  end
  doc.blocks = out
  return doc
end

return { { Pandoc = lead_in }, { Image = inline_svg, Header = part }, { Div = view, Span = view } }
