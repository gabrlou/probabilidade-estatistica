---
titulo: "Base de Dados e Dicionário — Tabela 2.1 de Bussab & Morettin (Companhia MB)"
arquivos_origem:
  - "../../trabalho/dados-bussab.txt"
  - "../../trabalho/TabelaBussabMorettin.xlsx"
referencia_bibliografica: "Bussab, W. de O.; Morettin, P. A. Estatística Básica (Tabela 2.1, Capítulo 2)"
observacoes: 36
variaveis: 8
---

# Base de Dados do Trabalho — Companhia MB (Bussab & Morettin, Tabela 2.1)

> **Arquivos originais em `trabalho/`:**
> - `trabalho/dados-bussab.txt` — **Arquivo principal exigido no enunciado** (texto separado por tabulações/espaços, sem linha de cabeçalho).
> - `trabalho/TabelaBussabMorettin.xlsx` — Planilha Excel de referência contendo a Tabela 2.1 formatada conforme o livro *Estatística Básica* (Bussab & Morettin).

**Contexto dos dados:** Informações sobre estado civil, grau de instrução, número de filhos, salários (expressos em múltiplos/frações do salário mínimo), idade (medida em anos e meses) e região de procedência de **36 empregados da seção de orçamento da Companhia MB**.

---

## Alertas Técnicos Importantes (Para o R e para IAs)

### 1. Como importar `dados-bussab.txt` corretamente no R

O arquivo `dados-bussab.txt` **não possui cabeçalho** (`header = FALSE`) e utiliza **múltiplas tabulações consecutivas (`\t\t`)** para alinhamento visual das colunas (por exemplo, após `casado` e `1oGrau`).

- **ERRADO:** `read.delim("dados-bussab.txt")` ou `read.table("dados-bussab.txt", sep = "\t")` — o argumento `sep = "\t"` interpreta dois `\t\t` seguidos como uma coluna vazia (`NA`), corrompendo a tabela!
- **CORRETO:** Usar `read.table()` com o separador padrão (`sep = ""`, que agrupa qualquer quantidade de espaços/tabs consecutivos):

```r
dados <- read.table("dados-bussab.txt", header = FALSE, dec = ".")
colnames(dados) <- c(
  "id", "estado_civil", "grau_instrucao", "n_filhos",
  "salario", "idade_anos", "idade_meses", "regiao"
)
head(dados)
```

### 2. Diferenças entre `dados-bussab.txt` e `TabelaBussabMorettin.xlsx`

Existem diferenças importantes entre os dois arquivos fornecidos na pasta `trabalho/` que merecem atenção (e podem enriquecer os comentários na Questão 1d e Questão 2d):

| Aspecto | `dados-bussab.txt` (usado no R) | `TabelaBussabMorettin.xlsx` (livro original) |
| :--- | :--- | :--- |
| **Cabeçalho** | Não possui (36 linhas puras de dados) | Possui título (linhas 1–3), cabeçalho duplo (linhas 4–5) e fonte (linha 42) |
| **Grau de Instrução** | `"1oGrau"`, `"2oGrau"`, `"Superior"` | `"fundamental"`, `"médio"`, `"superior"` |
| **Região de Procedência** | `"interior"`, `"capital"`, `"outro"` | `"interior"`, `"capital"`, `"outra"` |
| **Nº de filhos dos solteiros** | Preenchido como **`0`** para todos os 16 solteiros ($n = 36$ válidos) | Marcado com **`-`** (ausente/`NA` para os 16 solteiros; apenas os 20 casados têm contagem registrada) |

> **Dica para o relatório:** O enunciado pede explicitamente para usar `dados-bussab.txt`. Portanto, em `dados-bussab.txt`, todos os 36 registros têm valor numérico em `n_filhos` (com `0` para solteiros e para casados sem filhos), mas vale mencionar na crítica/interpretação dos dados que, na tabela original de Bussab & Morettin (`TabelaBussabMorettin.xlsx`), a variável número de filhos não havia sido coletada para funcionários solteiros (`-`), tendo sido imputada como `0` no arquivo `.txt`.

---

## Dicionário de Variáveis (Referência para Questão 1c e 1d)

| Coluna | Nome sugerido | Valores em `dados-bussab.txt` | Classificação Estatística | Tipo adequado no R |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `id` | `1` a `36` | **Identificador** (não é variável de análise quantitativa) | `character` ou `integer` (identificador) |
| 2 | `estado_civil` | `solteiro`, `casado` | **Qualitativa nominal** | `factor` (2 níveis) |
| 3 | `grau_instrucao` | `1oGrau`, `2oGrau`, `Superior` | **Qualitativa ordinal** | `factor(..., ordered = TRUE)` |
| 4 | `n_filhos` | `0, 1, 2, 3, 5` | **Quantitativa discreta** | `integer` |
| 5 | `salario` | `4.00` a `23.30` (salários mínimos) | **Quantitativa contínua** | `numeric` (`double`) |
| 6 | `idade_anos` | `20` a `48` (anos completos) | Parte inteira da idade (quantitativa) | `integer` |
| 7 | `idade_meses` | `0` a `11` (meses adicionais além dos anos completos) | Parte complementar em meses (`0`–`11`) | `integer` |
| 8 | `regiao` | `interior`, `capital`, `outro` | **Qualitativa nominal** | `factor` (3 níveis) |
| *(derivada Q1e)* | `idade_completa` | `idade_anos + idade_meses / 12` | **Quantitativa contínua** | `numeric` (`double`) |

---

## Tabela Completa dos Dados (36 Observações)

A tabela abaixo reproduz integralmente `dados-bussab.txt` (indicando entre parênteses na coluna `n_filhos` onde o `.xlsx` original trazia `-` para solteiros):

| ID | Estado Civil | Grau de Instrução (`.txt` / `.xlsx`) | Nº Filhos (`.txt`) | Salário (SM) | Idade (Anos) | Idade (Meses) | Região (`.txt`) |
| --: | :--- | :--- | :---: | ---: | ---: | ---: | :--- |
| 1 | solteiro | `1oGrau` *(fundamental)* | 0 *(`-`)* | 4.00 | 26 | 3 | interior |
| 2 | casado | `1oGrau` *(fundamental)* | 1 | 4.56 | 32 | 10 | capital |
| 3 | casado | `1oGrau` *(fundamental)* | 2 | 5.25 | 36 | 5 | capital |
| 4 | solteiro | `2oGrau` *(médio)* | 0 *(`-`)* | 5.73 | 20 | 10 | outro |
| 5 | solteiro | `1oGrau` *(fundamental)* | 0 *(`-`)* | 6.26 | 40 | 7 | outro |
| 6 | casado | `1oGrau` *(fundamental)* | 0 | 6.66 | 28 | 0 | interior |
| 7 | solteiro | `1oGrau` *(fundamental)* | 0 *(`-`)* | 6.86 | 41 | 0 | interior |
| 8 | solteiro | `1oGrau` *(fundamental)* | 0 *(`-`)* | 7.39 | 43 | 4 | capital |
| 9 | casado | `2oGrau` *(médio)* | 1 | 7.59 | 34 | 10 | capital |
| 10 | solteiro | `2oGrau` *(médio)* | 0 *(`-`)* | 7.44 | 23 | 6 | outro |
| 11 | casado | `2oGrau` *(médio)* | 2 | 8.12 | 33 | 6 | interior |
| 12 | solteiro | `1oGrau` *(fundamental)* | 0 *(`-`)* | 8.46 | 27 | 11 | capital |
| 13 | solteiro | `2oGrau` *(médio)* | 0 *(`-`)* | 8.74 | 37 | 5 | outro |
| 14 | casado | `1oGrau` *(fundamental)* | 3 | 8.95 | 44 | 2 | outro |
| 15 | casado | `2oGrau` *(médio)* | 0 | 9.13 | 30 | 5 | interior |
| 16 | solteiro | `2oGrau` *(médio)* | 0 *(`-`)* | 9.35 | 38 | 8 | outro |
| 17 | casado | `2oGrau` *(médio)* | 1 | 9.77 | 31 | 7 | capital |
| 18 | casado | `1oGrau` *(fundamental)* | 2 | 9.80 | 39 | 7 | outro |
| 19 | solteiro | `Superior` *(superior)* | 0 *(`-`)* | 10.53 | 25 | 8 | interior |
| 20 | solteiro | `2oGrau` *(médio)* | 0 *(`-`)* | 10.76 | 37 | 4 | interior |
| 21 | casado | `2oGrau` *(médio)* | 1 | 11.06 | 30 | 9 | outro |
| 22 | solteiro | `2oGrau` *(médio)* | 0 *(`-`)* | 11.59 | 34 | 2 | capital |
| 23 | solteiro | `1oGrau` *(fundamental)* | 0 *(`-`)* | 12.00 | 41 | 0 | outro |
| 24 | casado | `Superior` *(superior)* | 0 | 12.79 | 26 | 1 | outro |
| 25 | casado | `2oGrau` *(médio)* | 2 | 13.23 | 32 | 5 | interior |
| 26 | casado | `2oGrau` *(médio)* | 2 | 13.60 | 35 | 0 | outro |
| 27 | solteiro | `1oGrau` *(fundamental)* | 0 *(`-`)* | 13.85 | 46 | 7 | outro |
| 28 | casado | `2oGrau` *(médio)* | 0 | 14.69 | 29 | 8 | interior |
| 29 | casado | `2oGrau` *(médio)* | 5 | 14.71 | 40 | 6 | interior |
| 30 | casado | `2oGrau` *(médio)* | 2 | 15.99 | 35 | 10 | capital |
| 31 | solteiro | `Superior` *(superior)* | 0 *(`-`)* | 16.22 | 31 | 5 | outro |
| 32 | casado | `2oGrau` *(médio)* | 1 | 16.61 | 36 | 4 | interior |
| 33 | casado | `Superior` *(superior)* | 3 | 17.26 | 43 | 7 | capital |
| 34 | solteiro | `Superior` *(superior)* | 0 *(`-`)* | 18.75 | 33 | 7 | capital |
| 35 | casado | `2oGrau` *(médio)* | 2 | 19.40 | 48 | 11 | capital |
| 36 | casado | `Superior` *(superior)* | 3 | 23.30 | 42 | 2 | interior |
