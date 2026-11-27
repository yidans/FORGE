#!/usr/bin/env python3
"""Patch five labels of the WSDM workflow figure so that it states the ranking rule used in the ANS paper.

  python3 patch_fig1.py Figure_1.pdf Figure_1_ans.pdf

Everything else in the figure is untouched. Labels changed (old -> new):
  Stage II box, lines 3-4:  "density screen · q(M) / PBIC secondary"  ->  "convergence · density / GOF test · BIC"
  Stage II selection:       "M0 = arg min q(M)"                        ->  "adequate first, / then lowest BIC"
  Stage III state:          "LLM proposes one edit (a_t)"              ->  "LLM proposes one-term edits"
  Stage III evaluation:     "q(M)"                                     ->  "checks · BIC"
  Stage III decision:       "Eligible and q(M') < q(M_t)?"             ->  "M' ranks above M_t?"
  Stage III title:          "Agentic Specification Refinement"         ->  "Diagnostic Specification Refinement"
"""
import sys
import pymupdf as fitz

SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-BoldItalic.ttf"
src, dst = sys.argv[1], sys.argv[2]
doc = fitz.open(src)
page = doc[0]
c = lambda r, g, b: (r / 255, g / 255, b / 255)
INK, BLUE, BEIGE, TEAL, NAVY, YELLOW, GREY = c(16, 16, 16), c(220, 234, 247), c(246, 235, 219), c(182, 229, 220), c(10, 88, 122), c(255, 253, 163), c(122, 122, 122)
fs, fi = fitz.Font(fontfile=SANS), fitz.Font(fontfile=SERIF)


def cover(rect, fill):
    page.draw_rect(fitz.Rect(*rect), color=None, fill=fill, width=0)


def centred(parts, cx, base, size, color):
    """parts: list of (text, 'lsb'|'lsi', relative size, baseline shift)."""
    font = {"lsb": fs, "lsi": fi}
    w = sum(font[f].text_length(t, fontsize=size * k) for t, f, k, _ in parts)
    x = cx - w / 2
    for t, f, k, dy in parts:
        page.insert_text((x, base + dy), t, fontname=f, fontfile={"lsb": SANS, "lsi": SERIF}[f], fontsize=size * k, color=color)
        x += font[f].text_length(t, fontsize=size * k)
    return w


# the one label that is real text: remove it from the text layer, then rewrite it
old = fitz.Rect(751.3, 645.9, 941.6, 659.2)
page.add_redact_annot(old, fill=YELLOW)
page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
t = "Diagnostic Specification Refinement"
page.insert_text((941.6 - fs.text_length(t, fontsize=11), 656.6), t, fontname="lsb", fontfile=SANS, fontsize=11, color=GREY)

cover((619, 233.6, 751, 255.2), BLUE)
centred([("convergence · density", "lsb", 1, 0)], 685, 242.6, 9.6, INK)
centred([("GOF test · BIC", "lsb", 1, 0)], 685, 253.4, 9.6, INK)

cover((618, 380.8, 742, 402.0), BEIGE)
centred([("adequate first,", "lsb", 1, 0)], 682.9, 389.8, 9, INK)
centred([("then lowest BIC", "lsb", 1, 0)], 682.9, 400.0, 9, INK)

cover((633, 476.6, 766.5, 491.2), TEAL)
centred([("LLM proposes one-term edits", "lsb", 1, 0)], 699.5, 487.6, 9.4, INK)

cover((831, 517.0, 890, 537.6), NAVY)
cover((888, 522.0, 896, 534.0), NAVY)
centred([("M′", "lsi", 1.1, 0), (" ranks above", "lsb", 1, 0)], 860.4, 525.4, 8.2, (1, 1, 1))
centred([("M", "lsi", 1.1, 0), ("t", "lsi", 0.75, 1.6), ("?", "lsb", 1, 0)], 860.4, 535.4, 8.2, (1, 1, 1))

cover((815, 571.6, 909, 582.6), BLUE)
centred([("checks · BIC", "lsb", 1, 0)], 861.7, 580.4, 8.6, INK)

doc.save(dst, garbage=3, deflate=True)
for name, r in {"s2": (600, 200, 760, 410), "s3": (610, 440, 950, 660)}.items():
    fitz.open(dst)[0].get_pixmap(matrix=fitz.Matrix(3, 3), clip=fitz.Rect(*r)).save(f"after_{name}.png")
fitz.open(dst)[0].get_pixmap(matrix=fitz.Matrix(2, 2)).save("after_full.png")
print("ok", fitz.open(dst)[0].rect)
