# Apêndice de calibração clínica MoeaBench

O material foi gerado a partir de `calibration/audit_report.html` do repositório MoeaBench.
Relatório original: **moeabench v0.14.0 Calibration**.
Problemas identificados: **4**. Imagens capturadas: **16**.

## Instalação na monografia

Copie o diretório completo `mb-pendice/` ao lado de `main.tex`.
No preâmbulo, acrescente: `\input{mb-pendice/preambulo}`.
No corpo, após o comando `\appendix` ou dentro do ambiente de apêndices que sua classe define:

```latex
\chapter{Relatório de calibração clínica do MoeaBench}
\input{mb-pendice/conteudo}
```

O preâmbulo usa `pdflscape`, para permitir leitura das matrizes amplas em páginas A4 na horizontal.
As legendas identificam cada problema e tipo de informação; resultados não foram recalculados.
Os arquivos `figuras/*.png` são capturas do HTML renderizado, incluindo as cores e os gráficos Plotly.

Para reconstruir, execute o script `gerar_mb_pendice.py` a partir do HTML original.
