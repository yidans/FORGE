"""Third patch of the workflow figure (2026-11-26). Input: figures/fig_forge_workflow.pdf as left by patch_workflow_figure_v2.py.
1. Output quote (illustrative text): the sentence that ranked club membership above closure is replaced; estimates of
   different kinds of term are not compared in size (Section 3.3.4).
2. Post-fit interpretation box: names the two layers of Stage IV.
Usage: python3 patch_workflow_figure_v3.py src.pdf out.pdf"""
import sys
import pymupdf as fitz
doc = fitz.open(sys.argv[1]); page = doc[0]
pm = page.get_pixmap(matrix=fitz.Matrix(2, 2))
def bg(x, y):
    r, g, b = pm.pixel(int(x * 2), int(y * 2))[:3]; return (r / 255, g / 255, b / 255)
def col(h): return ((h >> 16) / 255, ((h >> 8) & 255) / 255, (h & 255) / 255)
spans = [s for b in page.get_text("dict")["blocks"] for l in b.get("lines", []) for s in l["spans"]]
quote = [s for s in spans if s["font"] == "LiberationSans-Italic" and s["bbox"][1] < 100 and s["bbox"][0] > 480]
assert len(quote) == 8 and "mattered even more" in quote[2]["text"]
box = [s for s in spans if s["font"].startswith("FrankRuhl") and 190 < s["bbox"][1] < 240 and s["bbox"][0] > 800]
assert [s["text"].strip() for s in box] == ["Interpret ERGMs as", "human-understandable", "narratives"]
qr = fitz.Rect(min(s["bbox"][0] for s in quote) - 1, min(s["bbox"][1] for s in quote), max(s["bbox"][2] for s in quote) + 2, max(s["bbox"][3] for s in quote) + 1)
br = fitz.Rect(min(s["bbox"][0] for s in box) - 1, min(s["bbox"][1] for s in box), max(s["bbox"][2] for s in box) + 2, max(s["bbox"][3] for s in box) + 1)
page.add_redact_annot(qr, fill=bg(qr.x0 + 2, qr.y1 + 3)); page.add_redact_annot(br, fill=bg(br.x1 + 3, br.y0 + 6))   # a point inside the box, clear of its border and text
page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
segs = [("\"People who had friends in common were often friends with each other.", col(0x0a76a0)),
        ("People were also more likely to be connected to others who later ended up in the same club.", col(0xc14f14)),
        ("In other words, the two future clubs were already taking shape in the friendship network before the formal split happened.\"", col(0x101010))]
size, font, x0, width, lead = 10.9, "heit", quote[0]["origin"][0], 304.0, 11.8
x, y = x0, quote[0]["origin"][1]
sp = fitz.get_text_length(" ", fontname=font, fontsize=size)
for text, c in segs:
    for w in text.split():
        wl = fitz.get_text_length(w, fontname=font, fontsize=size)
        if x > x0 and x + wl > x0 + width: x, y = x0, y + lead
        page.insert_text((x, y), w, fontname=font, fontsize=size, color=c); x += wl + sp
for i, line in enumerate(["Technical reading of", "each term and a plain-", "language summary"]):
    page.insert_text((box[0]["origin"][0], box[0]["origin"][1] + i * 13.2), line, fontname="tibo", fontsize=11, color=(0, 0, 0))
doc.save(sys.argv[2], garbage=3, deflate=True)
p2 = fitz.open(sys.argv[2])[0]
p2.get_pixmap(matrix=fitz.Matrix(2.0, 2.0), clip=fitz.Rect(470, 0, 960, 250)).save("after_v3.png")
print("lines of the quote end at y =", round(y, 1))
