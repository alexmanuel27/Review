#!/bin/bash
# build.sh DIR : compile every .tex in DIR via a build copy with local shims (newtx->mathptmx, IEEEtranM+mciteplus, babel spanish->english). Build check only; Alex compiles the real thing.
cd "$1"
printf '\\ProvidesPackage{newtxtext}\\RequirePackage{mathptmx}\n' > newtxtext.sty
cp /usr/share/texlive/texmf-dist/bibtex/bst/mciteplus/IEEEtranM.bst IEEEtran.bst
for f in $(ls *.tex | grep -v '^_build_'); do
  b=${f%.tex}; s="_build_$b"
  sed -E -e 's/\\usepackage\[[^]]*spanish[^]]*\]\{babel\}/\\usepackage[english]{babel}/' -e 's/\\usepackage\{cite\}/\\usepackage{cite}\\usepackage{mciteplus}/' "$f" > "$s.tex"
  for i in 1; do pdflatex -interaction=nonstopmode "$s.tex" >/dev/null 2>&1; bibtex "$s" >/dev/null 2>&1; pdflatex -interaction=nonstopmode "$s.tex" >/dev/null 2>&1; pdflatex -interaction=nonstopmode "$s.tex" >/dev/null 2>&1; done
  mv "$s.pdf" "$b.pdf" 2>/dev/null
  echo "== $b: $(pdfinfo $b.pdf 2>/dev/null | grep Pages | tr -s ' ')  undefined:$(grep -c 'undefined' $s.log) overfull:$(grep -c Overfull $s.log) errors:$(grep -c '^!' $s.log)"
done
