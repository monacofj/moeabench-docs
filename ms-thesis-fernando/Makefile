.PHONY: all pdf check clean

# Verifica as dependencias (incluindo os 3 arquivos abnTeX2 locais) antes de invocar latexmk; evita falhas LaTeX
# sucessivas por ausencia de pacotes do TeX Live.
REQUIRED_TEX_FILES := memoir.cls babel.sty english.ldf brazilian.ldf \
    abntex2cite.sty abntex2abrev.sty abntex2-options.bib \
    ifthen.sty calc.sty setspace.sty ifpdf.sty ifxetex.sty url.sty lmodern.sty lastpage.sty indentfirst.sty \
    xcolor.sty graphicx.sty float.sty tikz.sty tikz-cd.sty \
    microtype.sty hyphenat.sty textpos.sty eso-pic.sty \
    makebox.sty pdfpages.sty amsmath.sty amssymb.sty \
    multicol.sty multirow.sty longtable.sty threeparttablex.sty \
    booktabs.sty listings.sty needspace.sty pdflscape.sty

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
	    printf 'Arquivos do TeX Live ausentes:%s\n' "$$missing" >&2; \
	    printf 'Em Debian/Ubuntu, instale:\n' >&2; \
	    printf '  sudo apt install latexmk texlive-latex-recommended texlive-latex-extra texlive-lang-portuguese texlive-fonts-recommended texlive-pictures\n' >&2; \
	    exit 1; \
	fi

clean:
	latexmk -C main.tex
