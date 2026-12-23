.PHONY: paper check
paper: output/pdf/centered.pdf output/pdf/moderate.pdf output/pdf/fibres.pdf output/pdf/paths.pdf

output/pdf/%.pdf: %.tex
	mkdir -p tmp/pdfs output/pdf
	pdflatex -halt-on-error -interaction=nonstopmode -output-directory=tmp/pdfs $<
	pdflatex -halt-on-error -interaction=nonstopmode -output-directory=tmp/pdfs $<
	cp tmp/pdfs/$*.pdf $@

check:
	@python3 local_checks.py
	@python3 check.py
	@python3 upper_checks.py
	@python3 continuation_checks.py

PYTHON ?= python3
.PHONY: collection
collection: paper
	pdflatex -halt-on-error -interaction=nonstopmode -output-directory=tmp/pdfs collection.tex
	pdflatex -halt-on-error -interaction=nonstopmode -output-directory=tmp/pdfs collection.tex
	$(PYTHON) bundle.py
