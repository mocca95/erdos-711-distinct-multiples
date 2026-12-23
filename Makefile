.PHONY: paper check
paper: output/pdf/centered.pdf output/pdf/moderate.pdf

output/pdf/%.pdf: %.tex
	mkdir -p tmp/pdfs output/pdf
	pdflatex -halt-on-error -interaction=nonstopmode -output-directory=tmp/pdfs $<
	pdflatex -halt-on-error -interaction=nonstopmode -output-directory=tmp/pdfs $<
	cp tmp/pdfs/$*.pdf $@

check:
	@python3 local_checks.py
	@python3 check.py
	@python3 upper_checks.py
