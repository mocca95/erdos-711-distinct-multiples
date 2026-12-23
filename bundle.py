"""Combine the four papers with distinct local link targets. Requires pypdf 6."""
from pathlib import Path
from pypdf import PdfReader, PdfWriter
from pypdf.generic import ArrayObject, NameObject

folder = Path("output/pdf")
papers = ["moderate", "centered", "fibres", "paths"]
writer = PdfWriter()
cover = PdfReader("tmp/pdfs/collection.pdf")
if len(cover.pages) != 1:
    raise ValueError("Check cover length")
writer.add_page(cover.pages[0])
writer.add_outline_item("Contents", 0)
expected = {}
for name, count in zip(papers, (7, 7, 6, 7)):
    reader = PdfReader(folder / (name + ".pdf"))
    if len(reader.pages) != count:
        raise ValueError("Update the cover's page ranges")
    first = len(writer.pages)
    for page in reader.pages:
        writer.add_page(page)
    parent = writer.add_outline_item(reader.metadata.title, first)
    for item in reader.outline:
        if not isinstance(item, list):
            writer.add_outline_item(item.title, first + reader.get_destination_page_number(item),
                                    parent=parent)
    # Hyperref reuses names such as section.1 across manuscripts.
    dests = reader.named_destinations
    for i in range(first, first + count):
        for j, annot in enumerate(writer.pages[i].get("/Annots", [])):
            action = annot.get_object().get("/A")
            if action and action.get("/S") == "/GoTo":
                dest = dests[str(action["/D"])]
                target = first + reader.get_destination_page_number(dest)
                if not first <= target < first + count:
                    raise ValueError("Destination outside its paper")
                action[NameObject("/D")] = ArrayObject(
                    [writer.pages[target].indirect_reference, *dest.dest_array[1:]])
                expected[i, j] = target

writer.add_metadata({"/Author": "Tony Montero Canete",
                     "/Title": "Distinct multiples in translated intervals | Erdős problem 711"})
out = folder / "erdos-711.pdf"
writer.write(out)
result = PdfReader(out)
for (i, j), target in expected.items():
    action = result.pages[i]["/Annots"][j].get_object()["/A"]
    if action["/D"][0] != result.pages[target].indirect_reference:
        raise ValueError("Broken reference on page " + str(i+1))
print(f"{out}: {len(result.pages)} pages, {len(expected)} internal references checked")
