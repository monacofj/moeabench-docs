# Dissertação de mestrado — MoeaBench

Fontes LaTeX da dissertação de Fernando Ferreira da Silva, adaptados ao padrão USPSC/ICMC. O arquivo principal é `main.tex`. Execute os comandos a partir de `msc-thesis-fernando/`.

## Estrutura

- `main.tex` — documento principal, ordem dos capítulos e configuração da classe USPSC.
- `pretextuais/` — dados institucionais (`dados.tex`), capa, resumo, abstract e ficha catalográfica em uso.
- `capitulos/` — capítulos principais; `capitulos/uso/` e `capitulos/fair/` contêm seus próprios arquivos, seções e figuras dos exemplos.
- `apendices/calibracao/` — apêndice de calibração, imagens capturadas e gerador a partir do relatório HTML do MoeaBench.
- `figuras/benchmarks/` e `figuras/moeabench/` — gráficos incorporados aos capítulos gerais.
- `referencias.bib` — bibliografia.
- `USPSC-classe/`, `USPSC-img/`, `USPSC-unidades.tex` e `USPSC-pre-textual-ICMC.tex` — arquivos estritamente necessários do modelo USPSC/ICMC. O seletor de unidade aceita apenas `ICMC`.

## Compilação

Em Debian/Ubuntu, instale de uma vez as dependências usadas pela dissertação:

```sh
sudo apt install latexmk texlive-latex-recommended texlive-latex-extra texlive-lang-portuguese texlive-fonts-recommended texlive-pictures
```

Os arquivos `abntex2cite.sty`, `abntex2abrev.sty` e `abntex2-options.bib` são distribuídos junto ao `main.tex`, portanto **não exigem** a instalação de `texlive-publishers`. O pacote `texlive-lang-portuguese` fornece o suporte ao idioma português brasileiro. O projeto utiliza português e inglês, sem exigir módulos de francês ou espanhol. O alvo `make check` detecta previamente arquivos LaTeX ausentes e informa como instalar o conjunto de dependências, antes de iniciar a compilação.

```sh
cd msc-thesis-fernando
make check    # verifica ferramentas e pacotes LaTeX antes da compilação
make          # compilação do PDF main.pdf
make clean    # remove auxiliares do LaTeX, não as figuras nem os fontes
```

O PDF de leitura `main.pdf` é um **artefato gerado** e não é versionado. Imagens PDF presentes em subpastas são **fontes gráficas** e permanecem versionadas. Não mova arquivos `USPSC-*` sem rever dependências da classe, que usa caminhos institucionais.

## Arquivos abnTeX2 incorporados

Este projeto incorpora, sem alterações funcionais, os arquivos `abntex2cite.sty`, `abntex2abrev.sty` e `abntex2-options.bib` da versão **1.9.7 (2018-11-24)** do abnTeX2. Os dois fontes `.sty` receberam apenas a substituição dos marcadores de versão/data usados no repositório upstream pelos valores da distribuição oficial. Fonte: https://github.com/abntex/abntex2 (os arquivos de distribuição também estão em https://ctan.org/pkg/abntex2). Copyright do grupo abnTeX2; licença **LaTeX Project Public License 1.3 ou posterior**, conforme os cabeçalhos dos arquivos e a distribuição oficial. As implementações permanecem com seus avisos originais. A inclusão da bibliografia de opções pelo pacote exige que `abntex2-options.bib` esteja no caminho de busca do BibTeX: aqui o arquivo fica na mesma pasta de `main.tex`.

## Capítulos integrados

A seção de uso é composta por `capitulos/uso/conteudo.tex` e `secoes/exemplo_*.tex`; seu preâmbulo define macros para as figuras `capitulos/uso/figuras/`.

O capítulo FAIR usa `capitulos/fair/conteudo.tex`, `fair-v2.tex` e exemplos numerados em `secoes/`. A revisão acadêmica foi produzida com dados do MoeaBench v0.16.1; as onze figuras dos exemplos 11–14 foram coletadas experimentalmente, e o exemplo 18 não utiliza figura. Os valores e arquivos gráficos foram preservados.

O apêndice reúne evidências do relatório `calibration/audit_report.html` da calibração MoeaBench v0.14.0 (quatro problemas e 16 imagens). A assinatura SHA-256 do HTML original encontra-se em `apendices/calibracao/audit_report-origem.sha256`. Para regenerá-lo, obtenha esse HTML original e execute da raiz `msc-thesis-fernando/`:

```sh
python3 apendices/calibracao/gerar_mb_pendice.py --source /caminho/para/calibration/audit_report.html --no-preview
```

O gerador requer Python, `beautifulsoup4` e `playwright`, com navegador Chromium instalado; escreve arquivos em `apendices/calibracao/`. **Atenção:** a regeneração sobrescreve os arquivos TeX e figuras do apêndice; examine o diff antes de efetivar mudanças. A prévia opcional pressupõe saída na estrutura padrão.

## Antes do depósito

Conferir `pretextuais/dados.tex`: título, autor, orientador, eventual coorientador, Cutter, data e dados institucionais; `pretextuais/resumo.tex` e `pretextuais/abstract.tex`: textos e palavras-chave. Substituir `pretextuais/ficha.pdf` pela ficha catalográfica definitiva quando disponível, e verificar a necessidade de folha de aprovação conforme instruções da instituição.

## Critério de limpeza

Apenas os arquivos necessários à dissertação e à sua reconstrução foram mantidos. Foram retirados o inventário de siglas em XLSX, a bibliografia demonstrativa, tutoriais, figuras e formulários de exemplo da distribuição USPSC, uma variante não utilizada da classe, estilos bibliográficos alternativos e 15 gráficos gerais de MoeaBench não referenciados no texto. A versão ativa usa o estilo `USPSC-classe/abntex2-alf-USPSC.bst`; as imagens `USPSC-img/CapaICMC.jpg` e `USPSC-img/USPSC-PaginaEmBranco.jpg` permanecem porque são utilizadas pela classe e pela capa. A ficha atual em `pretextuais/ficha.pdf` permanece no projeto até sua substituição pela oficial.

As imagens que permanecem em `figuras/moeabench/` são as sete efetivamente chamadas por `capitulos/mb.tex`. Os gráficos específicos de uso e FAIR permanecem junto aos respectivos capítulos. Diretórios sem arquivos versionados não aparecem no Git.

## Histórico da organização

A reorganização em `refactor/msc-thesis-latex-structure` separou capítulos, pré-textuais e apêndice; consolidou pastas gráficas gerais; removeu um PDF compilado versionado e instruções de instalação redundantes. O conteúdo científico dos capítulos e os arquivos internos da classe USPSC não foram modificados.
