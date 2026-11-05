# Plano 1 — projeto de pesquisa

Estrutura independente para redação seção por seção, preservando o rascunho anterior em `plano-pesquisa/` (branch `draft/plano-pesquisa`).

O documento principal é `main.tex`, com a classe LaTeX padrão `article`. A introdução aprovada está em `introducao.tex`, com a questão científica aprovada integralmente e o objetivo como subseção. A revisão será articulada em texto corrido, sem subseções.

Arquivos: `resumo.tex`, `introducao.tex`, `revisao.tex`, `metodologia.tex`, `contribuicoes.tex`, `cronograma.tex` e `referencias.bib`.

Para compilar, dentro de `plano1/`:

```sh
latexmk -pdf main.tex
```

As citações usam `natbib` e o estilo bibliográfico `plainnat` (autor-data). Os registros citados na introdução constam de `referencias.bib`. A implementação no MoeaBench será a materialização e o ambiente de avaliação do objetivo científico, não sua substituição.
