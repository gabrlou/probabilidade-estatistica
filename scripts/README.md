# Scripts de Montagem e Compilação do Relatório

Este diretório contém os scripts utilitários do projeto para manter a arquitetura modular em `trabalho/questoes/` sincronizada com o produto final em R Markdown (`trabalho/AT_Estatistica_Descritiva.Rmd`) e sua compilação oficial em PDF.

---

## 1. Montagem do Relatório em R Markdown (`montar-relatorio.sh`)

Concatena todos os módulos individuais em R Markdown (`trabalho/questoes/[0-9][0-9]-*.Rmd`) em um único documento `.Rmd` consolidado e autossuficiente:

```bash
./scripts/montar-relatorio.sh
```

- **Origem:** `trabalho/questoes/00-identificacao.Rmd` até `08-questao-08.Rmd`
- **Destino gerado:** `trabalho/AT_Estatistica_Descritiva.Rmd`

---

## 2. Montagem e Compilação Oficial em PDF (`compilar.sh`)

Executa a montagem do `.Rmd` consolidado e chama `scripts/compilar_pdf.py` (que compila via motor oficial do RStudio: `rmarkdown::render` + `knitr` + `pandoc` + TinyTeX):

```bash
./scripts/compilar.sh
```

- **Destino gerado:** `trabalho/AT_Estatistica_Descritiva.pdf`
