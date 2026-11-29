---
titulo: "Enunciado — Atividade Avaliativa (AT): Estatística Descritiva no R"
instituicao: "Universidade Federal de Goiás (UFG) — Instituto de Matemática e Estatística (IME)"
disciplina: "Probabilidade e Estatística"
docente: "Profa. Renata Mendonça"
valor: "10,0 pontos"
prazo_entrega: "30/11/2026"
formato_entrega: "Arquivo .pdf via SIGAA (gerado via RStudio + R Markdown) + arquivos auxiliares"
grupos: "Até 6 estudantes"
arquivo_origem: "../../trabalho/AT_Estatistica_Descritiva_RStudio_1.pdf"
tipo_origem: "PDF (3 páginas)"
base_dados: "../../trabalho/dados-bussab.txt"
---

# Atividade Avaliativa (AT) — Estatística Descritiva no R

> **Fonte original:** `trabalho/AT_Estatistica_Descritiva_RStudio_1.pdf`  
> **Universidade Federal de Goiás (UFG)** — Instituto de Matemática e Estatística  
> **Disciplina:** Probabilidade e Estatística | **Docente:** Profa. Renata

| Campo | Especificação |
| :--- | :--- |
| **Valor** | 10,0 pontos |
| **Prazo de entrega** | **30/11/2026** (exclusivamente pelo SIGAA em arquivo `.pdf` com os nomes dos componentes do grupo e nome do curso) |
| **Grupos** | Até 6 estudantes |
| **Ferramentas** | RStudio e R Markdown |

---

## Orientações Gerais

Utilize o arquivo `dados-bussab.txt`, correspondente à **Tabela 2.1 do Capítulo 2 de *Estatística Básica*, de Bussab e Morettin**.

- Cada grupo deverá produzir um **relatório em R Markdown** com os comandos utilizados (entradas), respectivas saídas, tabelas, gráficos e interpretações estatísticas.
- **Não basta apresentar apenas resultados numéricos.**
- É permitido utilizar funções e pacotes do R, identificando os procedimentos empregados.
- **Uso de IA:** Ferramentas de IA poderão ser utilizadas como auxílio, **porém deve-se priorizar comandos do R trabalhados em sala de aula**.
- Em situações em que houver dúvidas quanto à resolução da atividade, a nota final só será findada após **arguição oral** com todos os componentes do grupo em data e horários agendados entre docente e discentes.

---

## Questões da Avaliação

### Questão 1 — Conhecendo e preparando os dados (1,0 ponto)

- **a)** Importe o arquivo, apresente o comando utilizado e exiba as seis primeiras observações (caso não consiga importar o arquivo, utilize comandos de vetor e `data.frame` para construção da tabela).
- **b)** Identifique o número de observações e de variáveis.
- **c)** Atribua nomes adequados às variáveis e classifique cada uma quanto à natureza estatística. Trate o número do funcionário como identificador.
- **d)** Verifique a estrutura do banco e indique eventuais conversões necessárias para fatores.
- **e)** Explique as colunas de anos e meses de idade e crie uma variável que represente a idade em anos, com parte fracionária.

---

### Questão 2 — Tabelas de frequências para variáveis qualitativas e discretas (1,5 ponto)

- **a)** Para **Estado civil**, **Grau de instrução** e **Região de procedência**, construa tabelas de frequências absolutas e relativas.
- **b)** Apresente as frequências relativas em porcentagem.
- **c)** Identifique a categoria modal de cada variável.
- **d)** Para **número de filhos**, construa tabela com frequências absolutas, relativas e acumuladas. Comente se frequências acumuladas fazem sentido para todas as variáveis desta questão.
- **e)** Interprete brevemente a composição dos funcionários.

---

### Questão 3 — Distribuição de frequências em classes para Salário (1,5 ponto)

- **a)** Para **Salário** (em salários mínimos), determine mínimo, máximo e amplitude total.
- **b)** Construa distribuição agrupada em classes e justifique o número de classes e a amplitude escolhidos.
- **c)** Apresente limites, pontos médios, frequências absolutas, relativas e acumuladas.
- **d)** Determine a proporção de funcionários nas duas primeiras classes.
- **e)** Explique as informações preservadas e perdidas pelo agrupamento.

---

### Questão 4 — Representações gráficas (1,5 ponto)

Construa os seguintes gráficos:

- **a)** Gráfico de barras para **Grau de instrução**.
- **b)** Gráfico de setores para **Estado civil**.
- **c)** Histograma de **Salário**, com as classes da Questão 3.
- **d)** Boxplot de **Salário**.
- **e)** Boxplots comparativos de **Salário por Grau de instrução**.

> **Requisito obrigatório da Questão 4:** Apresente títulos, eixos e categorias adequados. Interprete os gráficos e explique a diferença entre gráfico de barras e histograma.

---

### Questão 5 — Medidas de posição e tendência central para Salário (1,5 ponto)

- **a)** Para **Salário**, calcule média aritmética, mediana e moda, caso exista.
- **b)** Determine $Q_1$, $Q_3$, $P_{10}$ e $P_{90}$; informe o método utilizado para calcular os quantis.
- **c)** Calcule o ponto médio entre o menor e o maior salário.
- **d)** Usando a tabela da Questão 3, calcule a média ponderada com pontos médios das classes e frequências absolutas como pesos.
- **e)** Compare a média ponderada agrupada à média dos dados originais e explique possíveis diferenças.
- **f)** Discuta se a média representa adequadamente o salário típico, considerando também a mediana.

---

### Questão 6 — Medidas de dispersão e *outliers* (1,0 ponto)

- **a)** Para **Salário**, calcule amplitude, variância amostral, desvio-padrão amostral e coeficiente de variação.
- **b)** Calcule o intervalo interquartílico ($IQR$).
- **c)** Identifique possíveis *outliers* pelo critério de $1,5 \times IQR$ ($1,5$ vez o intervalo interquartílico).
- **d)** Compare com o boxplot da Questão 4.
- **e)** Interprete a variabilidade salarial.

---

### Questão 7 — Escore padronizado (*Z-score*) (1,0 ponto)

- **a)** Calcule o escore $Z$ de cada salário, usando média e desvio-padrão amostral:
  $$Z_i = \frac{x_i - \bar{x}}{s}$$
- **b)** Acrescente uma coluna com os escores ao `data.frame`.
- **c)** Identifique os funcionários com maior e menor $Z$.
- **d)** Conte quantos funcionários têm $Z > 1$ e $Z < -1$.
- **e)** Interprete os valores positivos, negativos e nulos.

---

### Questão 8 — Análise bivariada: Salário por Grau de Instrução (1,0 ponto)

- **a)** Calcule média, mediana e desvio-padrão amostral dos salários por grau de instrução.
- **b)** Organize os resultados em tabela comparativa.
- **c)** Identifique o grupo com maior média e aquele com maior dispersão absoluta.
- **d)** Compare as medidas e os boxplots da Questão 4.
- **e)** Escreva conclusão de **10 a 15 linhas** sobre resultados e implicações possíveis para a gestão de pessoas, **sem inferir causalidade** a partir das comparações descritivas.

---

## Critérios de Avaliação e Regras de Entrega

### Critérios de Avaliação

| Critério | Peso |
| :--- | :---: |
| Comandos e procedimentos no R | **40%** |
| Interpretação e análise estatística | **40%** |
| Organização e apresentação do relatório | **20%** |

> A pontuação das questões totaliza 10,0 pontos. Os percentuais acima orientam a avaliação dos itens: **resultados sem comandos ou sem interpretações solicitadas não recebem pontuação integral**.

### Entrega

- Entregar o relatório gerado diretamente em `.pdf` (via Knit no R Markdown).
- Incluir os arquivos auxiliares necessários à reprodução da análise (ex.: `.Rmd` e `dados-bussab.txt`).
- O relatório deve identificar todos os integrantes, organizar as questões em seções e apresentar entradas, saídas e interpretações.
- **Evitar capturas de tela do console.**

### Observação de Escopo

- **Não são exigidos:** assimetria, curtose, médias geométrica e harmônica, nem moda para dados agrupados.

---

## Guia de Referência Cruzada (Questão → Comandos das Aulas)

> *Tabela de apoio para garantir o uso prioritário dos comandos trabalhados em sala de aula (Aulas 01, 02 e Apostila Itano).*

| Questão | Comandos do R vistos no material da disciplina | Onde consultar em `docs/aulas/` |
| :--- | :--- | :--- |
| **Q1** | `read.table()`, `head()`, `dim()`, `nrow()`, `ncol()`, `names()`/`colnames()`, `str()`, `as.factor()`/`factor()` | Aula 01, Aula 02, Apostila Itano (p. 6–8, 29) |
| **Q2** | `table()`, `prop.table()`, `cumsum()`, `data.frame()`, `round()`, `which.max()` | Aula 01 (Ex. 5), Aula 02 (Distribuição de frequências), Apostila Itano (p. 7) |
| **Q3** | `min()`, `max()`, `cut(..., breaks = ..., right = FALSE)`, `table()`, `prop.table()`, `cumsum()` | Aula 02 (Frequências), Apostila Itano (p. 10 — exemplo exato com `Salario` de Bussab!) |
| **Q4** | `barplot()`, `pie()`, `hist(..., breaks = ...)`, `boxplot(y)`, `boxplot(y ~ grupo)` | Aula 02 (Gráficos), Apostila Itano (p. 22–25 — exemplos exatos com dados de Bussab!) |
| **Q5** | `mean()`, `median()`, função `moda()`, `quantile(..., probs = ..., type = ...)`, `weighted.mean()`, `min()`, `max()` | Aula 01 (`weighted.mean`), Aula 02 (Tendência Central e Quartis) |
| **Q6** | `max() - min()`, `var()`, `sd()`, `CV = (sd/mean)*100`, `quantile()` / `IQR()`, filtro lógico `dados[... , ]` | Aula 02 (Dispersão, Quartis, Ex. 4) |
| **Q7** | `(x - mean(x)) / sd(x)` (ou `scale()`), `dados$Z <- ...`, `which.max()`, `which.min()`, `sum(Z > 1)`, `nrow()` | Aula 01 e Aula 02 (manipulação de colunas e filtros lógicos) |
| **Q8** | `tapply(dados$Salario, dados$Instrucao, mean/median/sd)` e `data.frame()` | Apostila Itano (p. 10 — `tapply`) e Aula 02 |
