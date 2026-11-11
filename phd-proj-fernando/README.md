# Projeto de doutorado — Fernando Ferreira da Silva

Projeto de pesquisa sobre análise de problemas multiobjetivos e suporte à tomada de decisões com o framework MoeaBench. Os fontes são independentes da dissertação e usam a classe padrão LaTeX `article`.

O documento principal é `main.tex`. Os capítulos e elementos estão organizados em `resumo.tex`, `introducao.tex`, `revisao.tex`, `metodologia.tex`, `contribuicoes.tex`, `cronograma.tex` (plano de trabalho) e `referencias.bib`. As citações usam `natbib` e o estilo `plainnat`.

## Compilação

Em Debian/Ubuntu, as dependências podem ser instaladas com:

```sh
sudo apt install latexmk texlive-latex-base texlive-latex-recommended texlive-lang-portuguese
```

Na raiz do repositório:

```sh
cd phd-proj-fernando
make check     # verifica ferramentas e pacotes antes de compilar
make           # gera main.pdf com latexmk, PDFLaTeX e BibTeX
make clean     # remove main.pdf e arquivos auxiliares
```

O alvo `make` executa `check` automaticamente. O PDF compilado é um artefato local, ignorado pelo Git. As fontes científicos e bibliográficos são preservados.
