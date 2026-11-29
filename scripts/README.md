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

## 2. Montagem e Compilação Oficial em PDF (`compilar.sh` / `compilar_pdf.py`)

Executa a montagem do `.Rmd` consolidado e chama `scripts/compilar_pdf.py` (compatível com **Windows, macOS e Linux**):

```bash
./scripts/compilar.sh
```

No Windows (PowerShell/CMD), caso não use Git Bash, você também pode rodar diretamente:

```powershell
python scripts/compilar_pdf.py
```

O `compilar_pdf.py` verifica automaticamente se `Rscript`, `pandoc`, os pacotes R (`rmarkdown`, `knitr`, `tinytex`) e o motor LaTeX (`pdflatex`/`TinyTeX`) estão instalados, instalando o que faltar antes de gerar `trabalho/AT_Estatistica_Descritiva.pdf`.
