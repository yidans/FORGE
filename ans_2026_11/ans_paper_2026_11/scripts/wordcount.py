"""Word count of the main text by section (prose only).
Excludes floats (figures, tables and their captions), equations, inline math,
citations, cross-references and labels. Captions and table text are counted separately."""
import re
from pathlib import Path

def clean(t):
    t = re.sub(r'(?<!\\)%.*', '', t)
    t = re.sub(r'\\begin\{(equation|align|enumerate)\*?\}.*?\\end\{\1\*?\}',
               lambda m: m.group(0) if m.group(1) == 'enumerate' else ' ', t, flags=re.S)
    t = re.sub(r'\$[^$]*\$', ' ', t)
    t = re.sub(r'\\(citep|citet|cite|ref|eqref|label|input|includegraphics)\*?(\[[^]]*\])?\{[^}]*\}', ' ', t)
    t = re.sub(r'\\(section|subsection|subsubsection|paragraph)\*?\{[^}]*\}', ' ', t)
    t = re.sub(r'\\[a-zA-Z]+\*?(\[[^]]*\])?', ' ', t)
    t = re.sub(r'[{}~\\]', ' ', t)
    t = re.sub(r'\(\s*\)|\(\s*;\s*\)', ' ', t)
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.\-]*", t))

FLOAT = re.compile(r'\\begin\{(figure|table)\*?\}.*?\\end\{\1\*?\}', re.S)
def split_floats(s):
    floats = FLOAT.findall(s)
    caps = sum(clean(m) for m in re.findall(r'\\caption\{(.*?)\}\\label', s, re.S))
    return FLOAT.sub(' ', s), caps

rows, total, captot = [], 0, 0
for name in ['abstract', 'introduction', 'background', 'framework', 'design', 'results', 'discussion']:
    s = Path(f'sections/{name}.tex').read_text()
    if name == 'discussion':
        i = s.index('\\section{Conclusion}')
        parts = [('Discussion', s[:i]), ('Conclusion', s[i:])]
    else:
        parts = [(name.capitalize(), s)]
    for title, txt in parts:
        body, caps = split_floats(txt)
        # subsection breakdown
        subs = re.split(r'(\\subsection\{[^}]*\})', body)
        n = clean(body); rows.append((title, n, caps))
        if title != 'Abstract': total += n
        captot += caps
        if len(subs) > 1:
            for k in range(1, len(subs), 2):
                rows.append(('   ' + re.sub(r'\\subsection\{|\}', '', subs[k])[:58], clean(subs[k+1]), None))
for t, n, c in rows:
    print(f'{t:62s} {n:6d}' + (f'   (captions {c})' if c else ''))
print(f'{"Main text, excluding abstract, captions and tables":62s} {total:6d}')
print(f'{"Figure and table captions in sections":62s} {captot:6d}')
