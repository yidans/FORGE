import pymupdf as fitz
doc = fitz.open("src.pdf"); page = doc[0]
pm = page.get_pixmap(matrix=fitz.Matrix(2, 2))
def bg(x, y):
    r, g, b = pm.pixel(int(x * 2), int(y * 2))[:3]; return (r / 255, g / 255, b / 255)
def spans(pred):
    out = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                if pred(s): out.append(s)
    return out
jobs = []   # (rect, fill, [(text, x_center_or_left, baseline, font, size, color, align)])
# 1. third candidate: nodemix -> nodematch (nodemix with nodefactor on the same attribute is excluded by the compatibility rule)
s = spans(lambda s: 'nodemix("club")' in s["text"] and s["font"].startswith("LiberationSans"))[0]
jobs.append((fitz.Rect(s["bbox"]), bg(s["bbox"][2] + 6, (s["bbox"][1] + s["bbox"][3]) / 2), [('- nodematch("club")', s["origin"][0], s["origin"][1], "helv", 10, (0.063,) * 3, "l")]))
# 2. q(M_i) under the candidates -> BIC (selection is adequacy first, then BIC)
qs = spans(lambda s: s["text"].startswith("q(M"))
tails = spans(lambda s: 325 < s["bbox"][1] < 345 and 630 < s["bbox"][0] < 740 and not s["text"].startswith("q(M"))
for q in qs:
    x0, y0, x1, y1 = q["bbox"]; x1 = max([x1] + [t["bbox"][2] for t in tails if x0 < t["bbox"][0] < x0 + 22])
    jobs.append((fitz.Rect(x0 - 0.5, y0 - 0.5, x1 + 0.5, y1 + 1.5), bg(x0 - 1.5, (y0 + y1) / 2), [("BIC", (x0 + x1) / 2, q["origin"][1], "helv", 7, (0.063,) * 3, "c")]))
# 3. Stage IV heading -> post-fit interpretation, outside the numbered stages
t = spans(lambda s: s["text"].startswith("Stage IV") or (s["text"].strip() == "Interpretation" and s["bbox"][1] < 160))
grey = (0x7a / 255,) * 3
r = fitz.Rect(min(x["bbox"][0] for x in t), min(x["bbox"][1] for x in t), max(x["bbox"][2] for x in t), max(x["bbox"][3] for x in t))
cx = (r.x0 + r.x1) / 2
jobs.append((r, bg(r.x0 - 3, r.y0 + 3), [("Post-fit", cx, t[0]["origin"][1], "hebo", 12, grey, "c"), ("interpretation", cx, t[1]["origin"][1] if len(t) > 1 else t[0]["origin"][1] + 14.4, "hebo", 12, grey, "c")]))
for rect, fill, _ in jobs:
    page.add_redact_annot(rect, fill=fill)
page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
for rect, fill, texts in jobs:
    for text, x, base, font, size, color, align in texts:
        if align == "c": x -= fitz.get_text_length(text, fontname=font, fontsize=size) / 2
        page.insert_text((x, base), text, fontname=font, fontsize=size, color=color)
# 4. raster label "6-Star" -> "Degree" (k-star counts are not in the library; degree heterogeneity enters through gwdegree)
lab = fitz.Rect(168.0, 283.0, 215.3, 304.8)
page.draw_rect(lab, color=None, fill=bg(170, 285), width=0)
txt, size = "Degree", 11.5
w = fitz.get_text_length(txt, fontname="hebo", fontsize=size)
page.insert_text(((lab.x0 + lab.x1) / 2 - w / 2, 298.0), txt, fontname="hebo", fontsize=size, color=(0.49, 0.78, 0.31))
doc.save("fig_forge_workflow.pdf", garbage=3, deflate=True)
p2 = fitz.open("fig_forge_workflow.pdf")[0]
p2.get_pixmap(matrix=fitz.Matrix(1.25, 1.25)).save("after_full.png")
p2.get_pixmap(matrix=fitz.Matrix(3, 3), clip=fitz.Rect(150, 270, 240, 315)).save("after_star.png")
p2.get_pixmap(matrix=fitz.Matrix(2.2, 2.2), clip=fitz.Rect(470, 250, 960, 460)).save("after_right.png")
print(len(qs), len(tails), len(t), fitz.open("fig_forge_workflow.pdf")[0].rect)
