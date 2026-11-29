# Base de Conhecimento em Markdown (`docs/`)

Esta pasta concentra **todas as conversões em Markdown (`.md`)** dos materiais originais do repositório (`.Rmd`, `.pdf`, `.txt` e `.xlsx`), padronizadas com cabeçalhos YAML, fórmulas em LaTeX e blocos de código `r` para facilitar tanto o estudo humano quanto a leitura por agentes de IA.

## Mapa de Arquivos

### 1. Conteúdo das Aulas (`docs/aulas/markdown/`)

| Arquivo Markdown | Origem correspondente | Resumo do conteúdo |
| :--- | :--- | :--- |
| [01-introducao-r-e-probabilidade.md](./aulas/markdown/01-introducao-r-e-probabilidade.md) | `docs/aulas/Introduo_ao_R_e_Probabilidade_no_R_05-10-2026.Rmd` | Operações básicas, vetores, matrizes, `data.frame`, `weighted.mean`, `ifelse`, datas, combinatória, probabilidade com filtros e 8 exercícios. |
| [02-estatistica-descritiva-no-r.md](./aulas/markdown/02-estatistica-descritiva-no-r.md) | `docs/aulas/Estatstica_Descritiva_no_R_SIEngSoft_07-10-2026.Rmd` | Método estatístico, tipos de variáveis, amostragem, séries estatísticas, tabelas de frequência (`table`, `prop.table`, `cumsum`), tendência central, dispersão, quartis, gráficos e 9 exercícios. |
| [03-apostila-itano-estatistica-r.md](./aulas/markdown/03-apostila-itano-estatistica-r.md) | `docs/aulas/Itano-descriptive-stats.pdf` | Apostila IME-USP com sintaxe e exemplos em R (inclusive usando a própria base de Bussab & Morettin do trabalho!): `table`, `summary`, `tapply`, `cut`, `barplot`, `hist`, `boxplot`, `pie`, `plot`, testes de hipóteses e distribuições. |

### 2. Trabalho Final — Atividade Avaliativa (`docs/diretrizes/`)

| Arquivo Markdown | Origem correspondente | Resumo do conteúdo |
| :--- | :--- | :--- |
| [01-enunciado-atividade-avaliativa.md](./diretrizes/markdown/01-enunciado-atividade-avaliativa.md) | `docs/diretrizes/AT_Estatistica_Descritiva_RStudio_1.pdf` | Enunciado completo das 8 questões (10,0 pts, entrega até 30/11/2026), regras de avaliação e tabela cruzada Questão → Comandos das aulas. |
| [02-base-dados-bussab-morettin.md](./diretrizes/markdown/02-base-dados-bussab-morettin.md) | `docs/diretrizes/dados-bussab.txt` + `docs/diretrizes/TabelaBussabMorettin.xlsx` | Dicionário das 8 variáveis, comando correto de leitura (`read.table` sem `sep="\t"`), diferenças entre `.txt` e `.xlsx` e tabela completa das 36 linhas. |
| [03-guia-explicativo-arguicao.md](./diretrizes/markdown/03-guia-explicativo-arguicao.md) | `trabalho/AT_Estatistica_Descritiva.Rmd` | Guia passo a passo explicando cada decisão/comando do relatório final para estudo do grupo e preparação para eventual arguição oral. |

## Diretrizes para Agentes de IA ao Auxiliar no Trabalho

1. **Priorizar R Base das aulas:** O enunciado da Profa. Renata determina explicitamente: *"Ferramentas de IA poderão ser utilizadas como auxílio, porém deve-se priorizar comandos do R trabalhados em sala de aula"*. Evite substituir comandos básicos ensinados (`read.table`, `table`, `prop.table`, `cumsum`, `cut`, `tapply`, `mean`, `median`, `sd`, `var`, `quantile`, `barplot`, `pie`, `hist`, `boxplot`) por pipelines avançados do `tidyverse` sem necessidade.
2. **Importação de `dados-bussab.txt`:** Usar `read.table("dados-bussab.txt", header = FALSE)` — nunca `sep = "\t"`, pois o arquivo contém tabulações duplas de alinhamento.
3. **Interpretação estatística obrigatória:** 40% da nota vem dos comandos em R, **40% da interpretação estatística** e 20% da organização do relatório em R Markdown (`.Rmd` compilado via Knit diretamente para `.pdf`, sem capturas de tela do console).
