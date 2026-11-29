# Probabilidade e Estatística em R — Estudos e Trabalho Final (UFG)

Repositório de estudos e desenvolvimento da **Atividade Avaliativa (AT) — Estatística Descritiva no R** da disciplina de **Probabilidade e Estatística** (Instituto de Matemática e Estatística — UFG, Profa. Renata Mendonça), voltada aos cursos de Engenharia de Software e Sistemas de Informação.

---

## Organização do Repositório

Os arquivos originais de aula e suas versões convertidas para **Markdown (`.md`)** — prontas para leitura rápida e consulta por IAs — ficam centralizados em `docs/`:

```text
probabilidade-estatistica/
├── README.md                                           # Visão geral, entendimento do repositório e guia de estudos
├── docs/                                               # Base de conhecimento e materiais de apoio
│   ├── README.md                                       # Índice rápido da documentação e diretrizes para IAs
│   ├── aulas/
│   │   ├── markdown/                                   # Aulas convertidas para Markdown (.md)
│   │   │   ├── 01-introducao-r-e-probabilidade.md      # Aula 01 convertida (.Rmd -> .md)
│   │   │   ├── 02-estatistica-descritiva-no-r.md       # Aula 02 convertida (.Rmd -> .md)
│   │   │   └── 03-apostila-itano-estatistica-r.md      # Apostila IME-USP convertida (.pdf -> .md)
│   │   ├── Introduo_ao_R_e_Probabilidade_no_R_05-10-2026.Rmd
│   │   ├── Estatstica_Descritiva_no_R_SIEngSoft_07-10-2026.Rmd
│   │   └── Itano-descriptive-stats.pdf
│   └── diretrizes/
│       ├── AT_Estatistica_Descritiva_RStudio_1.pdf     # Enunciado original da AT
│       ├── TabelaBussabMorettin.xlsx                   # Planilha original do livro
│       ├── dados-bussab.txt                            # Base de dados oficial exigida no enunciado
│       └── markdown/
│           ├── 01-enunciado-atividade-avaliativa.md    # Enunciado completo da AT (.pdf -> .md) + mapa de comandos
│           ├── 02-base-dados-bussab-morettin.md        # Dicionário, alertas de leitura e tabela completa dos 36 dados
│           └── 03-guia-explicativo-arguicao.md         # Guia de estudo do relatório e preparação p/ arguição oral
├── scripts/                                            # Automação de montagem e compilação do relatório
│   ├── README.md                                       # Documentação dos scripts utilitários
│   ├── compilar.sh                                     # Monta o .Rmd e gera o PDF via scripts/compilar_pdf.py
│   ├── compilar_pdf.py                                 # Renderiza .Rmd -> .pdf via rmarkdown::render (motor RStudio)
│   └── montar-relatorio.sh                             # Concatena trabalho/questoes/*.Rmd -> trabalho/AT_Estatistica_Descritiva.Rmd
└── trabalho/                                           # [ENTREGA + SSOT MODULAR] Enunciado, dados e relatório final
    ├── questoes/                                       # Fonte Canônica da Verdade (SSOT) modularizada por questão
    │   ├── README.md                                   # Diretrizes de edição modular e reconstrução
    │   ├── 00-identificacao.Rmd                        # YAML, chunk setup, capa/identificação e introdução
    │   ├── 01-questao-01.Rmd                           # Questão 1
    │   ├── 02-questao-02.Rmd                           # Questão 2
    │   ├── 03-questao-03.Rmd                           # Questão 3
    │   ├── 04-questao-04.Rmd                           # Questão 4
    │   ├── 05-questao-05.Rmd                           # Questão 5
    │   ├── 06-questao-06.Rmd                           # Questão 6
    │   ├── 07-questao-07.Rmd                           # Questão 7
    │   └── 08-questao-08.Rmd                           # Questão 8
    ├── AT_Estatistica_Descritiva.Rmd                   # Produto final montado automaticamente (pronto p/ Knit no RStudio)
    └── AT_Estatistica_Descritiva.pdf                   # Relatório final compilado em PDF pronto para entrega
```

---

## Entendimento Geral do Conteúdo

### 1. O que cobrem os materiais de aula (`docs/aulas/markdown/`)
- **[Aula 01 — Introdução ao R e Probabilidade](./docs/aulas/markdown/01-introducao-r-e-probabilidade.md):** Sintaxe básica do R, vetores (`c`, `sum`, `mean`, `length`), matrizes (`matrix`, `dim`), tabelas de dados (`data.frame`, `nrow`, `str`, filtros `dados[condicao, ]`), média ponderada (`weighted.mean`), condicional (`ifelse`), combinatória (`factorial`) e cálculo de probabilidades ($P(A)$, $P(B)$, $P(A \cap B)$ e $P(A \cup B)$).
- **[Aula 02 — Estatística Descritiva no R](./docs/aulas/markdown/02-estatistica-descritiva-no-r.md):** Fases do método estatístico, classificação de variáveis (qualitativas e quantitativas discretas/contínuas), amostragem (`sample`), séries estatísticas, distribuição de frequências simples, relativas e acumuladas (`table`, `prop.table`, `cumsum`), medidas de tendência central (`mean`, `median`, função `moda`), medidas de dispersão (`var`, `sd`, amplitude, coeficiente de variação $CV$), quartis (`quantile`, $IQR$) e gráficos no R base (`barplot`, `pie`, `hist`, `boxplot`, `plot`).
- **[Apostila IME-USP — Tópicos de Estatística utilizando R](./docs/aulas/markdown/03-apostila-itano-estatistica-r.md):** Guia prático de funções estatísticas e gráficas do R. **Ponto-chave:** vários exemplos desta apostila (`table`, `summary`, `tapply`, `cut`, `barplot`, `boxplot`, `pie`) utilizam **exatamente a mesma Tabela 2.1 de Bussab & Morettin** cobrada no trabalho final!

### 2. O que pede o Trabalho Final (`docs/diretrizes/markdown/`)
- **Documento:** [Enunciado Completo da AT](./docs/diretrizes/markdown/01-enunciado-atividade-avaliativa.md)
- **Prazo e formato:** Entrega até **30/11/2026** pelo SIGAA em `.pdf` gerado via **R Markdown (`Knit`)** (sem prints de tela do console), em grupos de até 6 estudantes, valendo **10,0 pontos**.
- **Pesos da avaliação:** **40%** comandos/procedimentos no R (priorizando funções vistas em aula) + **40%** interpretação e análise estatística + **20%** organização/apresentação do relatório.
- **Escopo das 8 Questões sobre os 36 funcionários da Companhia MB (`dados-bussab.txt`):**
  1. **Q1 (1,0 pt):** Importação, dimensões, renomeação, classificação estatística, conversão para `factor` e criação da idade fracionária (`anos + meses/12`).
  2. **Q2 (1,5 pt):** Tabelas de frequências absolutas, relativas (%) e modas para variáveis qualitativas + acumuladas para `n_filhos` (discutindo quando frequência acumulada faz sentido).
  3. **Q3 (1,5 pt):** Amplitude total e agrupamento de `salario` em classes (`cut`), limites, pontos médios, frequências e discussão sobre ganho/perda de informação.
  4. **Q4 (1,5 pt):** Gráficos (`barplot` de instrução, `pie` de estado civil, `hist` de salário com as classes da Q3, `boxplot` geral e `boxplot` de salário por instrução) + diferença entre barras e histograma.
  5. **Q5 (1,5 pt):** Média, mediana, moda, quantis ($Q_1, Q_3, P_{10}, P_{90}$), ponto médio extremo e comparação entre média original e média ponderada pelas classes da Q3.
  6. **Q6 (1,0 pt):** Amplitude, variância, desvio-padrão, $CV$, $IQR$ e detecção de *outliers* pelo critério de $1,5 \times IQR$ comparado ao boxplot.
  7. **Q7 (1,0 pt):** Cálculo do *Z-score* dos salários, inclusão no `data.frame`, extremos, contagem fora de $[-1, 1]$ e interpretação.
  8. **Q8 (1,0 pt):** Média, mediana e desvio-padrão de salário por grau de instrução (`tapply`), tabela comparativa e texto conclusivo de 10 a 15 linhas para gestão de pessoas (sem inferir causalidade).

### 3. Pontos de Atenção Descobertos na Base de Dados
Consulte todos os detalhes em **[02-base-dados-bussab-morettin.md](./docs/diretrizes/markdown/02-base-dados-bussab-morettin.md)**:
1. **Sem cabeçalho e com tabs duplos:** `dados-bussab.txt` não tem cabeçalho e usa múltiplos `\t` seguidos para alinhar texto. Use `read.table("dados-bussab.txt", header = FALSE)` (não use `read.delim` nem `sep = "\t"`).
2. **Diferença entre `.txt` e `.xlsx` em `n_filhos`:** Na planilha original do livro (`TabelaBussabMorettin.xlsx`), os 16 funcionários `solteiro` possuem `-` (ausente) em número de filhos; já em `dados-bussab.txt` (arquivo oficial exigido no enunciado), esses campos estão preenchidos como `0`. Mencionar essa observação na análise crítica valoriza o relatório.
