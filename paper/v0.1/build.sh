set -e
cd /home/claude/pw
rm -f mdw/*.md
for f in md/*.md; do cp $f mdw/$(basename $f); done; python3 autowidth.py mdw/*.md
for f in s1 s2 s3 s4 s5 s6 s7 s8 s9 s10 s11 refs appendix_a; do cat mdw/$f.md; printf '\n\n'; done > paper_body.md
pandoc paper_body.md -o paper.tex -s --number-sections --no-highlight --columns=30 --toc-depth=2 -V documentclass=article -V fontsize=11pt -V papersize=a4 -V geometry:margin=26mm -V colorlinks=true -H header.tex -B before.tex
pdflatex -interaction=nonstopmode paper.tex >/tmp/pw1.log 2>&1 || true
pdflatex -interaction=nonstopmode paper.tex >/tmp/pw2.log 2>&1 || true
grep -E "^!|Undefined" /tmp/pw2.log | head -15
pdfinfo paper.pdf | grep Pages
