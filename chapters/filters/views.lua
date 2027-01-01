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
--       ## Title {.build} the slide is revealed one step per click (see below).
--       {.book-only}      (div or span) dropped from the slide view, without
--                         becoming notes (figures, long tables, asides).
--       ## Title {.book-only}  the whole section is dropped from the deck.
--       ::: {.answer}     click-to-reveal: a <details> whose `### Title` is the
--                         prompt. In the deck the next step also opens it.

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

-- Click to reveal. <details> works with a mouse, a keyboard, a screen reader
-- and no JavaScript; theme/a11y-slides.html ties it to the deck's steps and
-- opens it for printing.
local function answer(div)
  local first = div.content[1]
  local title = "Reveal the answer"
  if first and first.t == "Header" then
    title = pandoc.utils.stringify(first.content)
    div.content:remove(1)
  end
  title = title:gsub("&", "&amp;"):gsub("<", "&lt;")
  local cls = is_slides and "answer fragment custom" or "answer"
  local out = pandoc.List({ pandoc.RawBlock("html",
    '<details class="' .. cls .. '"><summary>' .. title .. "</summary>") })
  out:insert(pandoc.Div(div.content, pandoc.Attr("", { "answer-body" })))
  out:insert(pandoc.RawBlock("html", "</details>"))
  return out
end

-- Bracketed citations inside speaker notes are dropped from the deck, so its
-- References slide lists only the works cited on the slides themselves. The book
-- view keeps every citation.
local function uncite(inlines)
  local out = pandoc.List()
  for _, x in ipairs(inlines) do
    if x.t == "Cite" and x.citations[1].mode ~= "AuthorInText" then
      if #out > 0 and out[#out].t == "Space" then out:remove(#out) end
    else
      out:insert(x)
    end
  end
  return pandoc.Inlines(out)
end

local function view(el)
  if el.classes:includes("slide-only") and not is_slides then return {} end
  if el.classes:includes("book-only") and is_slides then return {} end
  if el.t == "Div" and el.classes:includes("prose") and is_slides then
    el.classes = pandoc.List({ "notes" })
    return el:walk({ Inlines = uncite })
  end
  if el.t == "Div" and el.classes:includes("answer") then return answer(el) end
  if el.t == "Div" then return box_title(el) end
  return nil
end

-- Prose placed before the first heading is the chapter's opening paragraph in
-- the book. A deck has no slide to hang it on as notes, so it is dropped there.
--
-- `## Title {.build}` reveals a slide one step at a time (deck only):
--   * the first block is visible from the start
--   * every later block appears on its own click: a paragraph, a box, a table,
--     a diagram; a top-level list appears item by item; in a .columns layout
--     the columns after the first appear one at a time
--   * corner illustrations (.illus) and speaker notes never count as steps
-- A box always arrives whole: its contents are one thought.
local function is_illus(b)
  if b.t ~= "Para" or #b.content ~= 1 or b.content[1].t ~= "Image" then return false end
  return b.content[1].classes:includes("illus")
end

local function skip(b)   -- blocks that are not slide content
  return b.t == "RawBlock" or is_illus(b)
    or (b.t == "Div" and (b.classes:includes("prose") or b.classes:includes("book-only")))
end

local function step(b, first)
  if b.t == "Div" and b.classes:includes("columns") then
    local seen = first
    for _, col in ipairs(b.content) do
      if col.t == "Div" and col.classes:includes("column") then
        if not seen then seen = true else col.classes:insert("fragment") end
      end
    end
    return b
  end
  if first then return b end
  if b.t == "BulletList" or b.t == "OrderedList" then
    return pandoc.Div({ b }, pandoc.Attr("", { "incremental" }))
  end
  if b.t == "Div" and b.classes:includes("answer") then
    -- one step shows the closed prompt, the next opens it
    return pandoc.Div({ b }, pandoc.Attr("", { "fragment" }))
  end
  if b.t == "Div" then
    b.classes:insert("fragment")
    return b
  end
  return pandoc.Div({ b }, pandoc.Attr("", { "fragment" }))
end

local function lead_in(doc)
  if not is_slides then return nil end
  local out, seen, building, first = pandoc.List(), false, false, true
  local dropping = false   -- inside a `## Title {.book-only}` section
  for _, b in ipairs(doc.blocks) do
    if b.t == "Header" and b.level <= 2 then
      dropping = b.classes:includes("book-only")
    end
    if dropping then
      -- not in the deck
    elseif b.t == "Header" then
      seen = true
      if b.level <= 2 then
        building, first = b.classes:includes("build"), true
      end
      out:insert(b)
    elseif not seen and b.t == "Div" and b.classes:includes("prose") then
      -- dropped
    elseif building and not skip(b) then
      out:insert(step(b, first))
      first = false
    else
      out:insert(b)
    end
  end
  doc.blocks = out
  return doc
end

return { { Pandoc = lead_in }, { Image = inline_svg, Header = part }, { Div = view, Span = view } }
