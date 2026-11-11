.PHONY: all pdf check clean

REQUIRED_TEX_FILES := article.cls fontenc.sty inputenc.sty babel.sty brazilian.ldf \
    amsmath.sty amssymb.sty microtype.sty geometry.sty natbib.sty \
    hyperref.sty plainnat.bst

all: pdf

pdf: check
	latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex

check:
	@for tool in pdflatex bibtex latexmk kpsewhich; do \
	    if ! command -v "$$tool" >/dev/null 2>&1; then \
	        printf 'Ferramenta ausente: %s\n' "$$tool" >&2; \
	        printf 'Instale as dependencias indicadas no README.md.\n' >&2; \
	        exit 1; \
	    fi; \
	done
	@missing=""; \
	for file in $(REQUIRED_TEX_FILES); do \
	    if ! kpsewhich "$$file" >/dev/null 2>&1; then \
	        missing="$$missing $$file"; \
	    fi; \
	done; \
	if [ -n "$$missing" ]; then \
	    printf 'Dependencias LaTeX ausentes:%s\n' "$$missing" >&2; \
	    printf 'Em Debian/Ubuntu, instale:\n' >&2; \
	    printf '  sudo apt install latexmk texlive-latex-base texlive-latex-recommended texlive-lang-portuguese\n' >&2; \
	    exit 1; \
	fi

clean:
	latexmk -C main.tex
