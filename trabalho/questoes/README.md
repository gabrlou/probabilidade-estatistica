# Questões Canônicas Modulares (`trabalho/questoes/`)

Este diretório armazena a **Fonte Canônica da Verdade (Single Source of Truth — SSOT)** de todo o conteúdo do relatório final em R Markdown (**Atividade Avaliativa — Estatística Descritiva no R**).

O conteúdo é particionado em arquivos modulares numerados, correspondentes à identificação/configuração inicial e a cada uma das 8 questões do trabalho.

---

## Estrutura dos Módulos

| Arquivo | Conteúdo |
| :--- | :--- |
| `00-identificacao.Rmd` | Cabeçalho YAML (`pdf_document`), chunk `setup`, identificação institucional, integrantes e introdução |
| `01-questao-01.Rmd` | Questão 1 — Preparação e Exploração dos Dados |
| `02-questao-02.Rmd` | Questão 2 — Tabelas de Frequências para Variáveis Qualitativas e Discretas |
| `03-questao-03.Rmd` | Questão 3 — Distribuição de Frequências em Classes para Salário |
| `04-questao-04.Rmd` | Questão 4 — Representações Gráficas |
| `05-questao-05.Rmd` | Questão 5 — Medidas de Tendência Central e Posição para Salário |
| `06-questao-06.Rmd` | Questão 6 — Medidas de Dispersão e Identificação de Outliers |
| `07-questao-07.Rmd` | Questão 7 — Escore Padronizado (*Z-score*) |
| `08-questao-08.Rmd` | Questão 8 — Análise de Salário por Grau de Instrução |

---

## Diretrizes de Contribuição

1. **Edição Exclusiva em `trabalho/questoes/`:**
   - Evite editar o arquivo consolidado `trabalho/AT_Estatistica_Descritiva.Rmd` diretamente. Ele é um artefato derivado e sobrescrito automaticamente pelo script de montagem.
2. **Reconstrução do `.Rmd` Final:**
   - Após editar qualquer questão, reconstrua o documento consolidado executando na raiz do repositório:
     ```bash
     ./scripts/montar-relatorio.sh
     ```
3. **Montagem + Compilação Oficial em PDF:**
   - Para montar o `.Rmd` e gerar `trabalho/AT_Estatistica_Descritiva.pdf` via `scripts/compilar_pdf.py` (`rmarkdown::render`):
     ```bash
     ./scripts/compilar.sh
     ```
