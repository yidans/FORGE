#!/usr/bin/env bash
# 每次改完正文后运行（2026-11-26 起用 Springer Nature 官方模板 sn-jnl，2024 年 12 月版）：
#   Downloads/Forge_ANS.tex        ← main.tex 合并成的单文件（sn-jnl，去掉 %% 注释）
#   Downloads/Forge_ANS_draft.pdf  ← 用 sn-jnl.cls + sn-basic.bst 编译的全文
#   Downloads/Forge_ANS_supplementary.tex/.pdf ← supplementary.tex（唯一一份补充材料）
#   Downloads/Forge_overleaf.zip   ← Overleaf 上传包：main.tex（同 Forge_ANS.tex）、sn-jnl.cls、sn-basic.bst、references.bib、用到的图
set -uo pipefail
P="$(cd "$(dirname "$0")/.." && pwd)"
DL="${DOWNLOADS:-$HOME/mnt/Downloads}"
B="${BUILD_DIR:-$HOME/forge_build_sn}"
cd "$P"
python3 scripts/flatten.py main.tex Forge_ANS.tex --strip-comments
rm -rf "$B" 2>/dev/null; mkdir -p "$B/figures"
cp Forge_ANS.tex references.bib sn-jnl.cls sn-basic.bst "$B"/
for f in $(grep -o 'includegraphics\(\[[^]]*\]\)\?{[^}]*}' Forge_ANS.tex | sed 's/.*{\(.*\)}/\1/'); do cp "$f" "$B/$f"; done
cd "$B"
pdflatex -interaction=nonstopmode Forge_ANS >/dev/null 2>&1
bibtex Forge_ANS >bibtex.out 2>&1
pdflatex -interaction=nonstopmode Forge_ANS >/dev/null 2>&1
pdflatex -interaction=nonstopmode Forge_ANS >/dev/null 2>&1
pdflatex -interaction=nonstopmode Forge_ANS >/dev/null 2>&1
echo "LaTeX errors: $(grep -c '^! ' Forge_ANS.log)"
grep -E "undefined" Forge_ANS.log | sort -u | head -5
grep -o 'Output written on.*' Forge_ANS.log
echo "warnings: overfull $(grep -c Overfull Forge_ANS.log), float-too-large $(grep -c 'Float too large' Forge_ANS.log), labels-changed $(grep -c 'may have changed' Forge_ANS.log), bookmark $(grep -c 'Difference (' Forge_ANS.log)"
cp Forge_ANS.pdf "$P/draft_preview.pdf"
# Supplementary Material (one file): flattened, compiled against the article's labels (main_labels.aux)
( cd "$P" && python3 scripts/flatten.py supplementary.tex Forge_ANS_supplementary.tex --strip-comments >/dev/null )
SU="$B/supp"; rm -rf "$SU" 2>/dev/null; mkdir -p "$SU"
cp "$P/Forge_ANS_supplementary.tex" sn-jnl.cls sn-basic.bst references.bib "$SU"/; grep -v '^\\bibcite' Forge_ANS.aux > "$SU/main_labels.aux"   # labels only: xr would also import \bibcite and duplicate the supplement's own citations
( cd "$SU" && pdflatex -interaction=nonstopmode Forge_ANS_supplementary >/dev/null 2>&1; bibtex Forge_ANS_supplementary >/dev/null 2>&1; for i in 1 2 3; do pdflatex -interaction=nonstopmode Forge_ANS_supplementary >/dev/null 2>&1; done
  echo "supplementary: $(grep -c '^! ' Forge_ANS_supplementary.log) errors, undefined refs/cites $(grep -cE '(Reference|Citation).*undefined' Forge_ANS_supplementary.log), overfull $(grep -c Overfull Forge_ANS_supplementary.log), $(grep -o 'Output written on.*' Forge_ANS_supplementary.log)" )
cp "$SU/Forge_ANS_supplementary.pdf" "$P/supplementary_preview.pdf"
cp "$P/Forge_ANS_supplementary.tex" "$DL/Forge_ANS_supplementary.tex"
cp "$SU/Forge_ANS_supplementary.pdf" "$DL/Forge_ANS_supplementary.pdf"
cp "$P/Forge_ANS.tex" "$DL/Forge_ANS.tex"
cp Forge_ANS.pdf "$DL/Forge_ANS_draft.pdf"
# Overleaf package
O="$B/overleaf"; mkdir -p "$O"; cp Forge_ANS.tex "$O/main.tex"; cp -R references.bib sn-jnl.cls sn-basic.bst figures "$O"/; cp "$P/Forge_ANS_supplementary.tex" "$O/supplementary.tex"; grep -v '^\\bibcite' Forge_ANS.aux > "$O/main_labels.aux"
( cd "$O" && rm -f ../Forge_overleaf.zip && zip -qr ../Forge_overleaf.zip main.tex supplementary.tex main_labels.aux references.bib sn-jnl.cls sn-basic.bst figures ) && cp "$B/Forge_overleaf.zip" "$DL/Forge_overleaf.zip"
# submission layout (ANS: double spacing, line and page numbers) -> draft_submission.pdf in the paper folder
S="$B/submission"; mkdir -p "$S/figures"; cp references.bib sn-jnl.cls sn-basic.bst "$S"/; cp -R figures/. "$S/figures/"
sed 's/\\documentclass\[pdflatex,sn-basic\]{sn-jnl}/\\documentclass[pdflatex,sn-basic,referee,lineno]{sn-jnl}/' Forge_ANS.tex > "$S/Forge_ANS_submission.tex"
( cd "$S" && pdflatex -interaction=nonstopmode Forge_ANS_submission >/dev/null 2>&1; bibtex Forge_ANS_submission >/dev/null 2>&1; pdflatex -interaction=nonstopmode Forge_ANS_submission >/dev/null 2>&1; pdflatex -interaction=nonstopmode Forge_ANS_submission >/dev/null 2>&1; pdflatex -interaction=nonstopmode Forge_ANS_submission >/dev/null 2>&1; echo "submission version: $(grep -c '^! ' Forge_ANS_submission.log) errors, $(grep -o 'Output written on.*' Forge_ANS_submission.log)" ) && cp "$S/Forge_ANS_submission.pdf" "$P/draft_submission.pdf"
ls -l "$DL/Forge_ANS.tex" "$DL/Forge_ANS_draft.pdf" "$DL/Forge_ANS_supplementary.tex" "$DL/Forge_ANS_supplementary.pdf" "$DL/Forge_overleaf.zip"
# cover letter (article class, 1-inch margins) -> Downloads/Forge_ANS_cover_letter.tex/.pdf
if [ -f "$P/cover_letter.tex" ]; then CL="$B/cover"; mkdir -p "$CL"; cp "$P/cover_letter.tex" "$CL/"; ( cd "$CL" && pdflatex -interaction=nonstopmode cover_letter >/dev/null 2>&1; pdflatex -interaction=nonstopmode cover_letter >/dev/null 2>&1; echo "cover letter: $(grep -c '^! ' cover_letter.log) errors, $(grep -o 'Output written on.*' cover_letter.log)" ); cp "$CL/cover_letter.pdf" "$DL/Forge_ANS_cover_letter.pdf"; cp "$P/cover_letter.tex" "$DL/Forge_ANS_cover_letter.tex"; fi
