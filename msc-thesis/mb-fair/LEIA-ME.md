# Capítulo FAIR para integrar à monografia MoeaBench

Este pacote preserva o capítulo original `fair.tex` e contém o texto `fair-v2.tex`
com revisão editorial acadêmica, cinco estudos experimentais e as onze figuras
geradas nos exemplos 11, 12, 13 e 14. O exemplo 18 não produz figura. A revisão
mantém as fórmulas, os valores de medição e a integração LaTeX já estabelecida.

## Estrutura

Coloque a pasta inteira **`mb-fair/`** ao lado de `main.tex`:

```text
monografia/
  main.tex
  mb-fair/
    preambulo.tex
    conteudo.tex
    fair-v2.tex
    fair-original.tex   # copia do original, apenas para arquivo
    secoes/
      exemplo_11.tex
      exemplo_12.tex
      exemplo_13.tex
      exemplo_14.tex
      exemplo_18.tex
    figuras/
      example_11_01_topology.pdf
      ...
      example_14_07_history.pdf
```

No **preâmbulo** do `main.tex`, adicione (apenas uma vez):

```latex
\input{mb-fair/preambulo}
```

No **corpo**, depois de abrir o capítulo de acordo com sua classe documental:

```latex
\chapter{Métricas FAIR na avaliação de aproximações de Pareto}
\input{mb-fair/conteudo}
```

Ou chame diretamente `\input{mb-fair/fair-v2}`: os dois caminhos inserem o
mesmo conteúdo; **não** carregue ambos simultaneamente. O conteúdo usa `\section`
como unidade de topo, seguindo a convenção do capítulo MoeaBench anterior.

O LaTeX deve ser compilado a partir da pasta do `main.tex`. Para referências
bibliográficas, este conteúdo reutiliza as chaves preexistentes
`deb2001multiobjective` e `zitzler2003performance`, usadas no `fair.tex`
original. O preâmbulo da monografia deve prover suporte a `\citep` (por exemplo,
via `natbib`).

## Fontes e fidelidade

- Coleta: `moeabench-revisao(3).zip`, pasta `batch/`.
- Versão relatada: MoeaBench `v0.16.1`.
- Exemplo 13: coleta atualizada em 17/10/2026 (horário local; registro UTC em 18/10), sem falhas e com figura gerada.
- As 11 figuras PDF incluídas são cópias exatas das produzidas pelo coletor.
- Não há imagens ilustrativas inventadas, dados simulados ou valores projetados.
- Os relatórios originais e o código integral dos exemplos permanecem no arquivo
  da coleta; as listagens no capítulo destacam apenas as operações relevantes.

O `fair-original.tex` é apenas uma cópia de preservação do capítulo de partida;
nenhum arquivo faz `\input` dele.

O arquivo independente `fair-v2-revisado.tex` entregue junto do ZIP é cópia
idêntica a `mb-fair/fair-v2.tex`. Os cinco arquivos em `secoes/` também foram
revistos integralmente; para incorporar todas as alterações, utilize o pacote
completo.
