---
titulo: "Apostila: Tópicos de Estatística utilizando R"
autores: "Fernando Itano e Soane Mota dos Santos"
orientadoras: "Denise Aparecida Botter e Mônica Carneiro Sandoval"
instituicao: "Instituto de Matemática e Estatística — Universidade de São Paulo (IME-USP)"
arquivo_origem: "../../conteudo-aulas/Itano-descriptive-stats.pdf"
tipo_origem: "PDF (32 páginas)"
relevancia_trabalho: "Altíssima — os exemplos de tabelas, resumos, tapply, cut e gráficos desta apostila utilizam exatamente a Tabela 2.1 de Bussab & Morettin exigida no trabalho final!"
topicos:
  - características do R e importação de dados (CSV, ODBC)
  - funções estatísticas descritivas (table, prop.table, summary, mean, var, sd, median, tapply, cut)
  - regressão linear (lm)
  - testes de hipóteses (t.test, prop.test, fisher.test)
  - testes de normalidade (shapiro.test, pacote nortest: ad.test, cvm.test, lillie.test, pearson.test, sf.test)
  - testes de homogeneidade de variâncias (bartlett.test, car::levene.test)
  - funções matemáticas (choose, factorial, sqrt)
  - gráficos no R (locator, text, barplot, hist, boxplot, pie, plot)
  - distribuições de probabilidade (d/p/q/r para Binomial, Poisson, Geométrica, Hipergeométrica, Uniforme, Exponencial, Normal, Gama, Qui-quadrado, t-Student, F-Snedecor)
  - exemplos práticos de categorização (cut, levels) e histogramas com curvas teóricas (curve)
---

# Apostila — Tópicos de Estatística utilizando R (IME-USP)

> **Fonte original:** `conteudo-aulas/Itano-descriptive-stats.pdf` (32 páginas)  
> **Autores:** Fernando Itano e Soane Mota dos Santos  
> **Orientadoras:** Denise Aparecida Botter e Mônica Carneiro Sandoval (IME-USP)  
> **Conexão direta com o Trabalho Final (AT):** Os exemplos das páginas 7–10 e 23–25 desta apostila utilizam exatamente os dados da **Tabela 2.1 de Bussab e Morettin (2003)** (`dados-bussab.txt`)!

---

## Sumário da Apostila

1. [Características do R](#1-características-do-r) *(p. 5)*
2. [Importação de Dados](#2-importação-de-dados) *(p. 6)*
3. [Funções Estatísticas Descritivas e Modelos Lineares](#3-funções-estatísticas-descritivas-e-modelos-lineares) *(p. 7–11)*
4. [Testes para Média Populacional (`t.test`)](#4-testes-para-a-média-populacional-e-comparação-de-duas-médias) *(p. 12–13)*
5. [Testes para Proporções e Independência (`prop.test`, `fisher.test`)](#5-testes-para-proporções-e-independência) *(p. 14–15)*
6. [Testes para Normalidade](#6-testes-para-normalidade) *(p. 16–18)*
7. [Testes para Comparação de Variâncias](#7-testes-para-comparação-de-variâncias) *(p. 19–20)*
8. [Funções Matemáticas](#8-funções-matemáticas) *(p. 21)*
9. [Gráficos no R](#9-gráficos-no-r) *(p. 22–25)*
10. [Distribuições de Probabilidade no R](#10-probabilidade-e-distribuições-no-r) *(p. 26–28)*
11. [Exemplos Práticos e Histogramas com Curvas Teóricas](#11-exemplos-práticos-e-histogramas-com-curvas-teóricas) *(p. 29–31)*
12. [Bibliografia](#12-bibliografia) *(p. 32)*

---

## 1. Características do R

- Não foi originalmente projetado para manipulação de dados em larga escala em memória, mas acessa bancos de dados via ODBC/SQL.
- Forma direta de acessar dados em planilhas: convertê-los para texto (`.csv` ou `.txt`) e importar.
- Salva a sessão em arquivo `.RData`, armazenando todos os objetos R para retomada posterior ou compartilhamento.
- Possui editor de scripts integrado, pacotes instaláveis via Internet (CRAN) mantidos por colaboradores no mundo todo, e geração de gráficos configuráveis em múltiplos formatos.

---

## 2. Importação de Dados

### Salvando e Lendo Arquivos CSV (`read.csv`)

No Excel, pode-se exportar a planilha em **Arquivo → Salvar como → CSV (separado por vírgulas)**. No R, usa-se `read.csv`:

```r
dados <- read.csv("caminho_e_nome_do_arquivo.csv", sep = ";", dec = ",", header = TRUE)
```

- **`sep`**: caractere separador de campos (no Excel em português costuma ser `";"`).
- **`dec`**: separador decimal (`"."` ou `","`).
- **`header`**: `TRUE` se a primeira linha contém os nomes das variáveis; `FALSE` se os dados já começam na primeira linha.
- **Caminhos no Windows/macOS:** usar barras normais `"C:/pasta/arquivo.csv"` ou barras invertidas duplas `"C:\\pasta\\arquivo.csv"`.

**Exemplo:**

```r
caries <- read.csv("C:/Analises descritivas/odonto/caries.csv", sep = ";", dec = ",", header = TRUE)
caries
#   X1 X10
# 1  2  12
# 2  3  15
# 3  4  18
# 4  5  22
```

### Arquivos em Banco de Dados (ODBC)

Permite acessar bancos de dados grandes via ODBC (*Open DataBase Connectivity*) diretamente do disco sem carregar toda a base na memória RAM.

---

## 3. Funções Estatísticas Descritivas e Modelos Lineares

> *Nota: Nos exemplos abaixo, `dados` refere-se à Tabela 2.1 de Bussab e Morettin (2003).*

### 3.1. Tabelas de Frequência (`table`)

Constrói tabelas de contagem simples (1 variável), cruzadas (2 variáveis) ou multidimensionais (3+ variáveis):

```r
# Tabela simples (1 variável)
table(dados$origem)
# Capital Interior   Outros
#      11       12       13

# Tabela de dupla entrada (2 variáveis)
table(dados$origem, dados$estciv)
#           Casado Solteiro
# Capital        7        4
# Interior       8        4
# Outros         5        8

# Tabela tripla (estratificada pela 3ª variável)
table(dados$origem, dados$estciv, dados$educa)
```

### 3.2. Tabela de Proporções (`prop.table`)

Converte uma tabela de contagens em proporções (frequências relativas):

```r
prop.table(table(dados$Educacao))
# Ensino Fundamental       Ensino Médio           Superior
#          0.3333333          0.5000000          0.1666667
```

### 3.3. Resumo Descritivo (`summary`)

- Para **variável quantitativa**: retorna mínimo (`Min.`), 1º quartil (`1st Qu.`), mediana (`Median`), média (`Mean`), 3º quartil (`3rd Qu.`), máximo (`Max.`) e quantidade de `NA`s.
- Para **variável qualitativa (`factor`)**: informa o número de observações em cada nível.
- **Observação importante:** Se uma variável qualitativa estiver codificada com números, use `as.factor()` (ex.: `summary(as.factor(dados$sexo))`) para o R não tratá-la como quantitativa.

```r
# Resumo geral de Salário
summary(dados$Salario)
#    Min. 1st Qu.  Median    Mean 3rd Qu.    Max.
#   4.000   7.553  10.160  11.120  14.060  23.300

# Resumo de Salário apenas para Casados
summary(dados$salario[dados$estciv == "Casado"])
#    Min. 1st Qu.  Median    Mean 3rd Qu.    Max.
#   4.560   8.743  11.930  12.120  15.030  23.300

# Resumo de Salário apenas para Solteiros
summary(dados$salario[dados$estciv == "Solteiro"])
#    Min. 1st Qu.  Median    Mean 3rd Qu.    Max.
#   4.000   7.257   9.045   9.871  11.690  18.750
```

### 3.4. Média (`mean`), Variância (`var`), Desvio-Padrão (`sd`) e Mediana (`median`)

Todas aceitam o argumento `na.rm`:
- `na.rm = TRUE`: ignora valores faltantes (`NA`) e calcula sobre os dados existentes.
- `na.rm = FALSE` (padrão): retorna `NA` (ou erro em versões antigas de `var`/`sd`) se houver valores ausentes.

```r
# Exemplos (na tabela original do livro, solteiros tinham NA em Filhos; os 20 casados têm média 1.65):
mean(dados$Filhos, na.rm = TRUE)   # [1] 1.65
var(dados$Filhos, na.rm = TRUE)    # [1] 1.607895
sd(dados$Filhos, na.rm = TRUE)     # [1] 1.268028
median(dados$Filhos, na.rm = TRUE) # [1] 2
```

### 3.5. Aplicando Funções por Grupo (`tapply`)

Aplica uma função a uma variável quantitativa segundo cada nível de um fator (ideal para a **Questão 8 do trabalho**!):

```r
# Sintaxe: tapply(variavel, fator, funcao)

tapply(dados$Salario, dados$Estado, summary)

tapply(dados$Salario, dados$Estado, var)
#   Casado Solteiro
# 24.12800 15.53465
```

### 3.6. Divisão de Dados em Classes (`cut`)

Divide uma variável contínua em intervalos/faixas (ideal para a **Questão 3 do trabalho**!):

```r
# Sintaxe: cut(variavel, breaks = faixas, labels = rotulos, right = TRUE/FALSE)
```

- `right = TRUE` (padrão): intervalo aberto à esquerda e fechado à direita `(a, b]`.
- `right = FALSE`: intervalo fechado à esquerda e aberto à direita `[a, b)` (notação `a |- b` de Bussab & Morettin!).

```r
# Agrupando Idade em classes fechadas à esquerda: [20,30), [30,40), [40,50)
table(cut(dados$Anos,
          breaks = c(20, 30, 40, 50),
          labels = c("20|-30", "30|-40", "40|-50"),
          right = FALSE))
# 20|-30 30|-40 40|-50
#      8     18     10

# Agrupando Salário em 5 classes de amplitude 4: [4,8), [8,12), [12,16), [16,20), [20,24)
table(cut(dados$Salario,
          breaks = c(4, 8, 12, 16, 20, 24),
          labels = c("4|-8", "8|-12", "12|-16", "16|-20", "20|-24"),
          right = FALSE))
#   4|-8  8|-12 12|-16 16|-20 20|-24
#     10     12      8      5      1
```

### 3.7. Modelo Linear (`lm`)

Ajusta modelos de regressão linear ($E(Y \mid x) = \alpha + \beta x$) ou ANOVA:

```r
# Com intercepto: E^(Y|x) = 80.5 + 0.9 * x
lm(Reacao ~ Idade, data = dados)

# Sem intercepto (- 1):
lm(Reacao ~ Idade - 1, data = dados)
```

---

## 4. Testes para a Média Populacional e Comparação de Duas Médias

### `t.test()` — Teste *t* de Student

```r
t.test(amostra1, amostra2 = NULL,
       alternative = c("two.sided", "less", "greater"),
       mu = 0, paired = FALSE, var.equal = FALSE, conf.level = 0.95)
```

- **`mu`**: média sob $H_0$ (1 amostra) ou diferença entre médias sob $H_0$ (2 amostras).
- **`paired`**: `TRUE` para amostras pareadas (antes/depois); `FALSE` para independentes.
- **`var.equal`**: `TRUE` assume variâncias populacionais iguais; `FALSE` aplica correção de Welch.

```r
# 1) Teste t para uma média populacional (H0: mu = 15)
amostra1 <- c(14.9, 13.4, 14.5, 13.5, 15.0, 13.9, 14.9, 16.4, 14.6, 15.4)
t.test(amostra1, mu = 15) # t = -1.2252, df = 9, p-value = 0.2516

# 2) Teste t para duas amostras independentes com variâncias iguais
amostra1 <- c(16.6, 13.4, 14.6, 15.1, 12.9, 15.2, 14.0, 16.6, 15.4, 13.0)
amostra2 <- c(15.8, 17.9, 18.2, 20.2, 18.1, 17.8, 18.3, 18.6, 17.0, 18.4)
t.test(amostra1, amostra2, var.equal = TRUE) # t = -6.0257, df = 18, p-value = 1.069e-05

# 3) Teste t pareado
t.test(amostra1, amostra2, paired = TRUE) # t = -5.3231, df = 9, p-value = 0.000479
```

---

## 5. Testes para Proporções e Independência

### 5.1. `prop.test()` — Teste para 1 ou mais proporções

```r
# 1 proporção (104 sucessos em 200 tentativas; H0: p = 0.6, sem correção de Yates)
prop.test(104, 200, 0.6, correct = FALSE)

# Comparação de 2 proporções
prop.test(c(104, 50), c(200, 95), correct = FALSE)
```

### 5.2. `fisher.test()` — Teste Exato de Fisher em Tabela de Contingência

Testa independência entre linhas e colunas em tabelas de contingência com marginais fixas:

```r
Trabalho <- matrix(
  c(1, 2, 1, 0,  3, 3, 6, 1,  10, 10, 14, 9,  6, 7, 12, 11),
  nrow = 4, ncol = 4,
  dimnames = list(
    Receita = c("< 15mil", "15-25mil", "25-40mil", "> 40mil"),
    Satisfacao = c("M.Insatisfeito", "P.Insatisfeito", "Mod.Satisfeito", "M.Satisfeito")
  )
)
fisher.test(Trabalho) # p-value = 0.7827
```

---

## 6. Testes para Normalidade

Verificam a hipótese nula ($H_0$) de que os dados provêm de uma distribuição Normal:

| Função | Pacote | Método | Tamanho amostral exigido |
| :--- | :--- | :--- | :--- |
| `shapiro.test(x)` | `stats` (nativo) | Shapiro-Wilk | $3 \le n \le 5000$ |
| `ad.test(x)` | `nortest` | Anderson-Darling | $n \ge 7$ |
| `cvm.test(x)` | `nortest` | Cramér-von Mises | $n \ge 7$ |
| `lillie.test(x)` | `nortest` | Lilliefors (Kolmogorov-Smirnov) | $n \ge 4$ |
| `pearson.test(x, n.classes, adjust)` | `nortest` | Qui-quadrado de Pearson | aceita `adjust = TRUE/FALSE` |
| `sf.test(x)` | `nortest` | Shapiro-Francia | $5 \le n \le 5000$ |

```r
amostra <- rnorm(10, mean = 10, sd = 4)
shapiro.test(amostra)
```

---

## 7. Testes para Comparação de Variâncias

Verificam a homogeneidade de variâncias ($H_0: \sigma_1^2 = \sigma_2^2 = \dots = \sigma_k^2$):

### 7.1. `bartlett.test()` (pacote nativo `stats`)

```r
# Via fórmula (variável ~ fator)
bartlett.test(Vendas ~ Mes, data = dados)

# Via lista de vetores
TimeA <- c(30, 25, 32, 22, 19, 26)
TimeB <- c(18, 24, 31, 28, 29, 30)
bartlett.test(list(TimeA, TimeB))
```

### 7.2. Teste de Levene (pacote `car`)

> **Nota sobre a apostila original (p. 20):** Na página 20 do PDF há um erro de digitação onde repetiram o texto descritivo do `bartlett.test`, mas o exemplo executa o **Teste de Levene** para homogeneidade de variâncias. Em versões modernas do pacote `car`, a função chama-se `leveneTest(Vendas ~ factor(Mes), data = dados)` (na época do R 2.x era `levene.test(dados$Vendas, dados$Mes)`).

---

## 8. Funções Matemáticas

| Operação | Sintaxe | Exemplo | Saída |
| :--- | :--- | :--- | :--- |
| Combinação $\binom{n}{k}$ | `choose(n, k)` | `choose(8, 5)` | `56` |
| Fatorial $x!$ | `factorial(x)` | `factorial(5)` | `120` |
| Raiz quadrada $\sqrt{x}$ | `sqrt(x)` | `sqrt(81)` | `9` |

---

## 9. Gráficos no R

### Opções gráficas comuns

- `xlim = c(inicio, fim)` / `ylim = c(inicio, fim)`: limites dos eixos X e Y.
- `xlab = "..."` / `ylab = "..."`: rótulos dos eixos X e Y.
- `main = "..."`: título principal do gráfico.
- `col = "..."` (ou vetor de cores): cores de preenchimento/traço (veja `colors()`).

### Funções auxiliares de anotação

- `locator(n, type)`: captura coordenadas clicadas com o mouse no gráfico interativo.
- `text(x, y, labels, cex, col)`: escreve rótulos de texto nas coordenadas `(x, y)`.

### 9.1. Gráfico de Barras (`barplot`) — Variáveis Qualitativas

```r
barplot(table(dados$estciv),
        col = c("blue", "red"),
        ylim = c(0, 25),
        space = 0.8, width = c(0.2, 0.2),
        main = "Estado Civil dos Funcionários",
        xlab = "Estado Civil", ylab = "Frequência")
```

### 9.2. Histograma (`hist`) — Variáveis Quantitativas

- `prob = TRUE` (ou `probability = TRUE`): plota a **densidade** no eixo Y (área total = 1).
- `prob = FALSE` (padrão): plota a **frequência absoluta** no eixo Y.
- `breaks`: vetor definindo os limites das classes (barras) do histograma.

```r
hist(cdnotas$Notas,
     main = "Histograma da variável Notas",
     prob = TRUE, xlab = "Notas", ylab = "Densidade",
     col = "pink", ylim = c(0, 0.3), col.main = "darkgray")
```

### 9.3. Boxplot (`boxplot`) — Univariado e Comparativo por Grupo

- `outline = TRUE` (padrão): plota os *outliers*; `FALSE` omite-os.

```r
# Boxplot simples de Salário
boxplot(dados$salario,
        main = "Boxplot de Salários",
        ylab = "Salários", col = "green")

# Boxplot comparativo de Salário por Grau de Instrução (Questão 4e do trabalho!)
boxplot(dados$salario ~ dados$educa,
        main = "Boxplot de Salários por Grau de Instrução",
        xlab = "Grau de Instrução", ylab = "Salários",
        col = c("yellow", "orange", "red"))
```

### 9.4. Gráfico de Setores / Pizza (`pie`)

```r
pie(table(dados$educa),
    main = "Gráfico de setores: Grau de Instrução")

# Dica não-interativa (para R Markdown, sem precisar clicar com locator()):
pct <- round(prop.table(table(dados$estciv)) * 100, 1)
rotulos <- paste0(names(pct), " (", pct, "%)")
pie(table(dados$estciv), labels = rotulos, main = "Estado Civil")
```

### 9.5. Gráfico de Dispersão (`plot`)

```r
plot(dados$idade, dados$salario, pch = 1, lwd = 2,
     main = "Gráfico de dispersão: Salário x Idade",
     xlab = "Idade (anos)", ylab = "Salários")
```

---

## 10. Probabilidade e Distribuições no R

No R, toda distribuição de probabilidade segue o padrão de **prefixo + sufixo da distribuição**:

- **`d`** (*density*): função de probabilidade $P(X = x)$ (discretas) ou densidade $f(x)$ (contínuas).
- **`p`** (*probability*): função de distribuição acumulada $P(X \le q)$ (se `lower.tail = TRUE`, padrão) ou $P(X > q)$ (se `lower.tail = FALSE`).
- **`q`** (*quantile*): quantil $x$ correspondente à probabilidade acumulada $p$ (inversa de `p`).
- **`r`** (*random*): gerador de números pseudoaleatórios segundo a distribuição.

Opções adicionais comuns: `lower.tail = TRUE/FALSE`, `log = FALSE`, `log.p = FALSE`. Ajuda: `?dnorm`, `help.search("distribution")`.

| Distribuição | Sufixo | Funções (`d / p / q / r`) | Parâmetros principais |
| :--- | :--- | :--- | :--- |
| **Binomial** | `binom` | `dbinom`, `pbinom`, `qbinom`, `rbinom` | `size` (`n`: ensaios), `prob` (`p`: prob. de sucesso) |
| **Poisson** | `pois` | `dpois`, `ppois`, `qpois`, `rpois` | `lambda` (taxa média de ocorrências) |
| **Geométrica** | `geom` | `dgeom`, `pgeom`, `qgeom`, `rgeom` | `prob` (`x` = nº de falhas antes do 1º sucesso) |
| **Hipergeométrica** | `hyper` | `dhyper`, `phyper`, `qhyper`, `rhyper` | `m` (tipo A), `n` (tipo B), `k` (extrações sem reposição) |
| **Uniforme** | `unif` | `dunif`, `punif`, `qunif`, `runif` | `min = 0`, `max = 1` |
| **Exponencial** | `exp` | `dexp`, `pexp`, `qexp`, `rexp` | `rate = 1` ($E(X) = 1/\text{rate}$, $Var(X) = 1/\text{rate}^2$) |
| **Normal** | `norm` | `dnorm`, `pnorm`, `qnorm`, `rnorm` | `mean = 0`, `sd = 1` |
| **Gama** | `gamma` | `dgamma`, `pgamma`, `qgamma`, `rgamma` | `shape`, `rate = 1` ($E(X) = \text{shape}/\text{rate}$) |
| **Qui-quadrado** | `chisq` | `dchisq`, `pchisq`, `qchisq`, `rchisq` | `df` (graus de liberdade), `ncp = 0` |
| **t-Student** | `t` | `dt`, `pt`, `qt`, `rt` | `df` (graus de liberdade), `ncp = 0` |
| **F-Snedecor** | `f` | `df`, `pf`, `qf`, `rf` | `df1` (GL numerador), `df2` (GL denominador) |

---

## 11. Exemplos Práticos e Histogramas com Curvas Teóricas

### Categorizando observações e renomeando níveis (`cut` + `levels`)

```r
salario <- c(12, 0.4, 5, 2, 50, 8, 3, 1, 4, 0.25)
intervalo <- cut(salario, breaks = c(0, 1, 5, max(salario)))
table(intervalo)

# Renomeando os níveis do fator
levels(intervalo) <- c("pobre", "rico", "rolando na grana")
table(intervalo)
```

### Criando `data.frame` e alterando nomes de colunas e linhas

```r
Peso <- c(60, 75, 55, 68)
Altura <- c(65, 61, 70, 65)
Genero <- c("Fe", "Fe", "M", "Fe")

estudo <- data.frame(P = Peso, H = Altura, G = Genero)
row.names(estudo) <- c("Maria", "Alice", "André", "Julia")
estudo
```

### Sobreposição de curvas teóricas em histogramas (`curve(..., add = TRUE)`)

```r
# 1) Uniforme [0, 1]
x <- runif(100)
hist(x, probability = TRUE, main = "Uniforme [0,1]", ylab = "Densidade", col = "yellow")
curve(dunif(x, 0, 1), add = TRUE)

# 2) Binomial (n = 10, p = 0.25)
n <- 10; p <- 0.25
x <- rbinom(100, n, p)
hist(x, probability = TRUE, ylab = "Densidade", col = "pink", main = "Binomial", ylim = c(0, 0.30))
xvalores <- 0:n
points(xvalores, dbinom(xvalores, n, p), type = "h", lwd = 3)
points(xvalores, dbinom(xvalores, n, p), type = "p", lwd = 3)

# 3) Normal Padrão N(0, 1)
x <- rnorm(100)
hist(x, probability = TRUE, col = "lightblue", main = "Normal(0,1)",
     ylab = "Densidade", ylim = c(0, 0.5), xlim = c(-3, 3))
curve(dnorm(x), add = TRUE)

# 4) Exponencial com média 2500 (rate = 1/2500)
x <- rexp(100, 1 / 2500)
hist(x, probability = TRUE, col = "lightgreen",
     main = "Exponencial com média = 2500", ylab = "Densidade")
curve(dexp(x, 1 / 2500), add = TRUE)
```

---

## 12. Bibliografia

- **Bussab, W. de O. e Morettin, P. A. (2003).** *Estatística Básica*, 5ª ed. São Paulo: Editora Saraiva.
- **The R Project for Statistical Computing (08/2006).** https://www.r-project.org
