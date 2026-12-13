-- Site-only bibliographic information for the immutable 1.0.1 companion.
-- This overlay is intentionally external to the tagged ZIP and its manifest.
local doi = "https://doi.org/10.5281/zenodo.25152525"
local release = "https://github.com/FelixLarry7/data-science-with-python/releases/tag/v1.0.1"

function Pandoc(doc)
  local filename = pandoc.path.filename(quarto.doc.input_file)
  if filename == "citation.qmd" then
    doc = doc:walk({Link = function(link)
      if link.target == "https://felixlarry7.github.io/data-science-with-python/" then
        link.target = doi
        link.attributes["style"] = "overflow-wrap: anywhere; white-space: normal;"
        link.content = {pandoc.Str(doi)}
        return link
      end
    end})
  elseif filename == "index.qmd" or filename == "downloads.qmd" then
    local line = pandoc.Para({pandoc.Link("Zenodo archive for version 1.0.1", doi),
      pandoc.Space(), pandoc.Str("·"), pandoc.Space(), pandoc.Link("GitHub release and checksum", release)})
    if filename == "index.qmd" then
      doc.blocks:insert(line)
    else
      for i, block in ipairs(doc.blocks) do
        if block.t == "Para" and pandoc.utils.stringify(block):match("Download SHA") then
          doc.blocks:insert(i+1, line)
          break
        end
      end
    end
  end
  return doc
end
