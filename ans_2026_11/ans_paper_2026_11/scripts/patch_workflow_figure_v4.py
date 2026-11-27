"""Synchronize the existing vector architecture figure with the current Methods.

Usage: python3 scripts/patch_workflow_figure_v4.py source.pdf output.pdf
Preserves the network illustrations and overall architecture layout.
"""
import sys
from collections import Counter
import textwrap
from pathlib import Path
import pymupdf as fitz
from matplotlib.font_manager import findfont, FontProperties

src, out = map(Path, sys.argv[1:3])
doc = fitz.open(src)
page = doc[0]
# Replace the original bright yellow wherever it was used, including an earlier patch.
for xref in page.get_contents():
    data = doc.xref_stream(xref)
    data = data.replace(b'1 .99215689 .6392157', b'1 .972549 .874510')
    doc.update_stream(xref, data)

INK = (0.10, 0.13, 0.16)
MUTED = (0.35, 0.39, 0.42)
BLUE = (0.039, 0.341, 0.478)
GREEN = (0.16, 0.48, 0.34)
TEAL = (0.714, 0.898, 0.863)
BEIGE = (0.965, 0.922, 0.859)
PALE = (1.0, 0.972549, 0.874510)
WHITE = (1, 1, 1)
font_specs = {'regular': {}, 'bold': {'weight': 'bold'}, 'italic': {'style': 'oblique'},
              'bolditalic': {'weight': 'bold', 'style': 'oblique'}}
fonts = {}
font_paths = {}
for name, opts in font_specs.items():
    path = findfont(FontProperties(family='DejaVu Sans', **opts))
    fonts[name] = fitz.Font(fontfile=path)
    font_paths[name] = path
    page.insert_font(fontname='dv_' + name, fontfile=path)

# Repaint only content that changes; the page's network drawings, boxes and major arrows remain.
areas = {
    'quote': fitz.Rect(483, 17, 802, 102),
    'coefficients': fitz.Rect(811, 40, 943, 100),
    'output_title': fitz.Rect(817, 7, 948, 27),
    'network_statistics': fitz.Rect(220, 311, 326, 328),
    'library_builder': fitz.Rect(43, 419, 347, 451),
    'builder_icon': fitz.Rect(18, 405, 56, 442),
    'library': fitz.Rect(13, 460, 280, 640),
    'proposal_terms': fitz.Rect(320, 486, 453, 606),
    'candidate_proposal': fitz.Rect(369, 336, 461, 380),
    'stage_one_title': fitz.Rect(335, 640, 594, 659),
    'stage_two_title': fitz.Rect(609, 123, 757, 156),
    'stage_three_title': fitz.Rect(750, 646, 943, 661),
    'stage_three_top': fitz.Rect(891, 630, 944, 645),
    'candidate_caption': fitz.Rect(480, 490, 592, 524),
    'stage_four_title': fitz.Rect(784, 125, 870, 165),
    'stage_four_body': fitz.Rect(806, 192, 933, 240),
    'selected_model': fitz.Rect(776, 297, 941, 348),
    'interpretation': fitz.Rect(776, 356, 941, 395),
    'usable_candidates': fitz.Rect(659, 279, 717, 296),
    'selection': fitz.Rect(620, 362, 747, 404),
    'evaluation': fitz.Rect(630, 232, 741, 258),
    'revised_evaluation': fitz.Rect(820, 562, 916, 584),
    'current_state': fitz.Rect(639, 448, 760, 475),
    'revised_equation': fitz.Rect(673, 587, 725, 603),
    'comparison': fitz.Rect(821, 513, 899, 541),
}
# The builder no longer represents a language-model call.
# Use the existing pale background of statistical operations.
new_backgrounds = {
    'quote': WHITE, 'coefficients': WHITE, 'output_title': (0.863, 0.906, 0.929),
    'network_statistics': (0.949, 0.949, 0.949), 'library_builder': (0.863, 0.918, 0.969),
    'builder_icon': WHITE, 'library': BEIGE, 'proposal_terms': TEAL,
    'candidate_proposal': TEAL, 'stage_one_title': WHITE, 'stage_two_title': WHITE,
    'stage_three_title': PALE, 'stage_three_top': PALE, 'candidate_caption': BEIGE, 'stage_four_title': WHITE, 'stage_four_body': TEAL,
    'selected_model': WHITE, 'interpretation': WHITE, 'usable_candidates': BEIGE,
    'selection': BEIGE, 'evaluation': (0.863, 0.918, 0.969),
    'revised_evaluation': (0.863, 0.918, 0.969), 'current_state': TEAL,
    'revised_equation': WHITE, 'comparison': PALE,
}
for x in [637, 677, 717]:
    key = f'rank_{x}'
    areas[key] = fitz.Rect(x, 327, x + 19, 342)
    new_backgrounds[key] = WHITE

# Match the remaining text to the same sans-serif family, including mathematical labels.
spans = [s for b in page.get_text('dict')['blocks'] for line in b.get('lines', []) for s in line['spans']]
pm = page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
remaining = []
for span in spans:
    rect = fitz.Rect(span['bbox'])
    if any(rect.intersects(area) for area in areas.values()):
        continue
    oldfont = span['font'].lower()
    style = ('bolditalic' if 'bold' in oldfont and ('italic' in oldfont or oldfont.endswith('gbi'))
             else 'bold' if 'bold' in oldfont or oldfont.endswith('gbi')
             else 'italic' if 'italic' in oldfont or 'oblique' in oldfont or oldfont.endswith('gi')
             else 'regular')
    pixels = Counter(pm.pixel(xx, yy)[:3]
                     for xx in range(max(0, int(rect.x0 * 2) - 2), min(pm.width, int(rect.x1 * 2) + 2), 2)
                     for yy in range(max(0, int(rect.y0 * 2) - 2), min(pm.height, int(rect.y1 * 2) + 2), 2))
    bg = tuple(v / 255 for v in pixels.most_common(1)[0][0])
    page.add_redact_annot(rect, fill=bg)
    rgb = fitz.sRGB_to_pdf(span['color'])
    size = min(span['size'], rect.width / max(fonts[style].text_length(span['text'], fontsize=1), 0.01))
    remaining.append((span['origin'], span['text'], size, style, rgb))
for key, rect in areas.items():
    page.add_redact_annot(rect, fill=new_backgrounds[key])
page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_NONE)
for origin, text, size, style, color in remaining:
    page.insert_text(origin, text, fontname='dv_' + style, fontfile=font_paths[style], fontsize=size, color=color)


def text(x, y, content, size=10, style='regular', color=INK, align='left', leading=None):
    """Coordinates give the first baseline, so every inserted line has a known position."""
    for i, line in enumerate(content.split('\n')):
        xx = x - (fonts[style].text_length(line, fontsize=size) / 2 if align == 'center' else 0)
        page.insert_text((xx, y + i * (leading or 1.2 * size)), line,
                         fontname='dv_' + style, fontfile=font_paths[style], fontsize=size, color=color)


diamond = page.new_shape()
diamond.draw_polyline([(788.995, 526.480), (860.230, 506.977), (931.493, 526.480), (860.230, 545.982)])
diamond.finish(color=BLUE, fill=BLUE, closePath=True, width=0.4)
diamond.commit()

text(872, 20, 'Illustrative output', 12.3, 'bold', BLUE, 'center')
text(488, 29, 'Illustrative interpretation', 9.0, 'bold', MUTED)
quote = ('People with common friends were more likely to be connected. '
         'Members who later joined the same club were more likely to be connected '
         'in the observed friendship network.')
lines = textwrap.wrap(quote, width=55)
text(488, 46, '\n'.join(lines), 10.2, 'italic', BLUE, leading=12.1)
text(877, 51, 'Illustrative coefficients', 8.0, 'bold', MUTED, 'center')
text(877, 66, 'Friendship formation', 9.4, 'italic', INK, 'center')
text(877, 79, '+ 0.3 baseline', 9.0, 'regular', INK, 'center')
text(877, 91, '+ 1.1 closure  + 1.8 same club', 7.4, 'regular', BLUE, 'center')
text(273, 324, 'Network statistics', 10.5, 'bold', INK, 'center')

# Fixed compatibility rules precede the language-model proposal.
page.draw_rect(fitz.Rect(42, 416, 349, 455), color=(0.60, 0.72, 0.84), fill=(0.863, 0.918, 0.969), width=0.6)
text(195, 440, 'Fixed rules construct the term library', 11.0, 'bold', INK, 'center')
page.draw_rect(areas['library'], color=None, fill=BEIGE)
text(25, 479, 'Term library', 13.0, 'bold')
text(25, 496, 'Examples available before the LLM call', 9.7, 'regular', MUTED)
for i, term in enumerate(['edges', 'gwesp(decay=0.5)', 'nodematch("club")', 'nodefactor("club")']):
    text(27, 521 + i * 17, '• ' + term, 11.0)
text(25, 601, 'Network and attribute types determine\nwhich terms are available.', 9.7, color=MUTED)
page.draw_rect(areas['proposal_terms'], color=(0.56, 0.79, 0.75), fill=TEAL, width=0.6)
text(386, 506, 'LLM proposes\nformation effects\nand corresponding\nterms', 10.3, 'bold', INK, 'center', leading=13)
text(386, 571, 'e.g., closure and\nsame-club preference', 9.3, 'regular', MUTED, 'center')
text(415, 349, 'Propose\ncandidate ERGM\nspecifications', 10.3, 'bold', INK, 'center')
# Network statistics also inform the LLM directly, alongside the domain description.
page.draw_line((342, 353), (363, 353), color=BLUE, width=1.3)
shape = page.new_shape()
shape.draw_polyline([(357, 350), (363, 353), (357, 356)])
shape.finish(color=BLUE, fill=BLUE, closePath=True)
shape.commit()
text(323, 654, 'Stage I: Candidate specification generation', 12.5, 'bold', MUTED, 'center')
text(683, 138, 'Stage II: Statistical\nscreening & selection', 12.4, 'bold', MUTED, 'center', leading=14)
text(861, 644, 'Stage III: Diagnostic\nspecification refinement', 12.4, 'bold', MUTED, 'center', leading=14)
text(827, 138, 'Stage IV:\nPost-fit\ninterpretation', 12.4, 'bold', MUTED, 'center', leading=14)
text(870, 205, 'Statistical interpretation\nand a plain-language\nsummary', 9.7, 'regular', INK, 'center', leading=12)
text(859, 311, 'Selected ERGM', 10.3, 'bold', INK, 'center')
text(859, 328, 'edges + gwesp(0.5)\n+ nodematch("club")', 10.0, 'italic', BLUE, 'center', leading=13)
text(859, 368, 'Statistical interpretation', 10.0, 'bold', INK, 'center')
text(859, 382, 'gwesp → triadic closure\nnodematch → homophily', 9.2, 'regular', BLUE, 'center', leading=11)
text(536, 505, 'Candidate\nspecifications (C)', 10.0, 'bold', INK, 'center', leading=12)
text(685, 292, 'Usable candidates', 10.3, 'italic', INK, 'center')
for x in [646.5, 686.5, 726.5]:
    text(x, 338, 'q · BIC', 6.8, 'regular', INK, 'center')
text(685, 378, 'Select the highest-ranked\nusable model', 9.3, 'bold', INK, 'center', leading=14)
text(685, 243, 'convergence · density\nGOF · q(M) · BIC', 9.2, 'bold', INK, 'center', leading=11)
text(868, 572, 'Fit + evaluate\nchecks · q(M) · BIC', 8.5, 'bold', INK, 'center', leading=10)
text(700, 459, 'Current state', 10.0, 'bold', INK, 'center')
text(700, 472, 'Sₜ = (Mₜ, Dₜ, Hₜ)', 9.0, 'italic', INK, 'center')
text(700, 599, 'M′ = Mₜ ⊕ aₜ', 9.3, 'italic', INK, 'center')
text(860, 524, 'M′ ranks above\nMₜ?', 8.2, 'bolditalic', WHITE, 'center', leading=10)
doc.save(out, garbage=3, deflate=True)
with fitz.open(out) as finished:
    finished[0].get_pixmap(matrix=fitz.Matrix(1.6, 1.6)).save(out.with_suffix('.png'))
print('Updated architecture:', out)
