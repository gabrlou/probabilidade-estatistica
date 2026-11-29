---
titulo: "Aula 02: Estatística Descritiva com R"
autora: "Profa. Renata Mendonça — IME/UFG"
data_aula: "07/10/2026"
turma: "Sistemas de Informação e Engenharia de Software"
arquivo_origem: "../../conteudo-aulas/Estatstica_Descritiva_no_R_SIEngSoft_07-10-2026.Rmd"
tipo_origem: "R Markdown (.Rmd)"
topicos:
  - método científico e fases do método estatístico
  - população, amostra e técnicas de amostragem (aleatória, proporcional estratificada, sistemática)
  - variáveis qualitativas e quantitativas (discretas e contínuas)
  - séries estatísticas (temporais, geográficas, específicas, frequências e conjugadas / dupla entrada)
  - exploração inicial no R (dim, head, str, summary)
  - dados absolutos e relativos
  - distribuições de frequência (simples, relativa, acumulada e relativa acumulada com cumsum)
  - medidas de tendência central (média, mediana, função para moda)
  - medidas de dispersão e posição (amplitude, desvio-padrão, variância, coeficiente de variação, quartis e IQR)
  - gráficos no R base (barplot, pie, hist, boxplot, plot de dispersão e linhas)
  - lista de 9 exercícios de fixação
---

# Aula 02 — Estatística Descritiva com R

> **Fonte original:** `conteudo-aulas/Estatstica_Descritiva_no_R_SIEngSoft_07-10-2026.Rmd`  
> **Docente:** Renata Mendonça — IME/UFG  
> **Público:** Sistemas de Informação e Engenharia de Software

---

## 1. Fundamentos da Estatística Descritiva

### Método Científico

**Método** é um conjunto de meios dispostos convenientemente para se chegar a um fim que se deseja. Dos métodos científicos destacam-se o método **experimental** e o **estatístico**:

- **Método experimental:** consiste em manter constantes todas as causas (fatores), exceto uma, e variar esta causa de modo que o pesquisador possa descobrir seus efeitos, caso existam. Aplica-se principalmente nas áreas de Física, Química, Saúde, etc.
- **Método estatístico:** diante da impossibilidade de se manter as causas constantes, admite todas essas causas presentes variando-as, registrando essas variações e procurando determinar, no resultado final, que influências cabem a cada uma delas.

### A Estatística e Fases do Método Estatístico

A **Estatística** é uma parte da matemática que fornece métodos para coleta, organização, descrição, análise e interpretação de dados para a utilização na tomada de decisões.

1. **Coleta de dados:** pode ser **direta** ou **indireta**.
   - **Coleta direta:** feita sobre elementos informativos de registro obrigatório (nascimentos, casamentos, óbitos, importação/exportação) ou pelo próprio pesquisador via inquérito/questionário. Subdivide-se em:
     - *Contínua:* feita continuamente (ex.: nascimentos e óbitos);
     - *Periódica:* realizada em intervalos constantes de tempo (ex.: censos);
     - *Ocasional:* realizada extemporaneamente para atender a uma conjuntura ou emergência (ex.: epidemias).
   - **Coleta indireta:** inferida de elementos conhecidos e/ou de outros fenômenos relacionados (ex.: mortalidade infantil obtida a partir de registros da coleta direta).
2. **Crítica dos dados:** revisão cuidadosa à procura de falhas e imperfeições para evitar erros grosseiros.
   - *Crítica externa:* visa às causas dos erros por parte do informante (distração ou má interpretação das perguntas);
   - *Crítica interna:* visa observar os elementos originais dos dados da coleta.
3. **Apuração dos dados:** processamento dos dados obtidos e organização a partir de critérios de classificação.
4. **Apresentação dos dados:** apresentação por meio de **tabelas** ou **gráficos**, fator determinante para condicionar e facilitar a análise.
5. **Análise dos resultados:** tirar conclusões sobre o todo a partir de partes representativas, abrangendo a **Estatística Descritiva** e a **Estatística Indutiva (ou Inferencial)** (que permite fazer inferências, conclusões e previsões).

---

## 2. Variáveis, População, Amostra e Amostragem

### Variáveis e seus Tipos

**Variável** é o conjunto de resultados possíveis de um fenômeno (ex.: sexo → masculino, feminino; quantidade de filhos → $0, 1, 2, \dots, n$).

- **Qualitativas:** valores expressos por atributos/categorias (sexo, cor da pele, estado civil, grau de instrução, etc.).
  - *(Nota complementar p/ AT: subdividem-se em **nominais**, sem hierarquia intrínseca, e **ordinais**, com ordem natural entre categorias).*
- **Quantitativas:** valores expressos em números (salários, idade, altura, etc.).
  - **Variável contínua:** valores tomados num intervalo de números reais (ex.: salário, altura).
  - **Variável discreta:** valores tomados em um conjunto enumerável $0, 1, 2, \dots, n$ (ex.: número de filhos).

### População e Amostra

- **População estatística (ou universo estatístico):** conjunto de entes portadores de, pelo menos, uma característica comum.
- **Amostra:** subconjunto finito de uma população. Para que conclusões indutivas sejam válidas, a amostra deve ser **representativa** (reproduzir as características básicas da população).

### Técnicas de Amostragem

**Amostragem** é o processo de seleção de uma parte da população para constituir uma amostra (probabilística, com seleção aleatória e probabilidades conhecidas, ou não probabilística).

#### 2.1. Amostragem Aleatória Simples (ou Casual)

Equivalente a um sorteio lotérico: numera-se a população de $1$ a $n$ e sorteiam-se $k$ elementos.

> **Exemplo:** Obter uma amostra representativa (10% da população) de uma escola com 90 alunos em relação à estatura dos estudantes.

```r
# Código opcional para simulação de 90 alturas entre 155 e 199 cm:
# set.seed(123)
# alturas_cm <- runif(90, min = 155, max = 199)
# alturas_metros <- round(alturas_cm / 100, 2)
# tabela_alturas_metros <- data.frame(ID = 1:90, Altura_m = alturas_metros)
# head(tabela_alturas_metros)

# Solução com vetor fixo de 90 alturas:
alturas <- c(
  1.90, 1.87, 1.56, 1.94, 1.59, 1.59, 1.95, 1.91, 1.78, 1.85,
  1.81, 1.83, 1.67, 1.90, 1.51, 1.58, 1.95, 1.90, 1.92, 1.85,
  1.74, 1.94, 1.83, 1.75, 1.80, 1.70, 1.78, 1.81, 1.69, 1.79,
  1.51, 1.53, 1.95, 1.55, 1.81, 1.87, 1.62, 1.67, 1.56, 1.61,
  1.56, 1.64, 1.92, 1.83, 1.85, 1.71, 1.85, 1.86, 1.79, 1.85,
  1.67, 1.87, 1.52, 1.78, 1.97, 1.78, 1.93, 1.55, 1.82, 1.74,
  1.89, 1.60, 1.78, 1.52, 1.90, 1.56, 1.72, 1.63, 1.56, 1.71,
  1.75, 1.61, 1.80, 1.62, 1.53, 1.88, 1.61, 1.91, 1.91, 1.86,
  1.70, 1.92, 1.77, 1.99, 1.98, 1.68, 1.58, 1.71, 1.97, 1.96
)
print(alturas)

# Sorteando 9 alturas aleatórias (10% de 90)
alturas_sorteadas <- sample(alturas, 9)
alturas_sorteadas
length(alturas_sorteadas)
```

#### 2.2. Amostragem Proporcional Estratificada

Considera subpopulações (**estratos**) e seleciona elementos proporcionalmente ao tamanho de cada estrato.

> **Exemplo:** Preservar na amostra de 9 alunos a proporção entre homens (`M`) e mulheres (`F`) dos 90 estudantes.

```r
# Criando um data frame com Altura e sexo (90 indivíduos)
dados <- data.frame(
  Altura = c(
    1.90, 1.87, 1.56, 1.94, 1.59, 1.59, 1.95, 1.91, 1.78, 1.85,
    1.81, 1.83, 1.67, 1.90, 1.51, 1.58, 1.95, 1.90, 1.92, 1.85,
    1.74, 1.94, 1.83, 1.75, 1.80, 1.70, 1.78, 1.81, 1.69, 1.79,
    1.51, 1.53, 1.95, 1.55, 1.81, 1.87, 1.62, 1.67, 1.56, 1.61,
    1.56, 1.64, 1.92, 1.83, 1.85, 1.71, 1.85, 1.86, 1.79, 1.85,
    1.67, 1.87, 1.52, 1.78, 1.97, 1.78, 1.93, 1.55, 1.82, 1.74,
    1.89, 1.60, 1.78, 1.52, 1.90, 1.56, 1.72, 1.63, 1.56, 1.71,
    1.75, 1.61, 1.80, 1.62, 1.53, 1.88, 1.61, 1.91, 1.91, 1.86,
    1.70, 1.92, 1.77, 1.99, 1.98, 1.68, 1.58, 1.71, 1.97, 1.56
  ),
  sexo = c(
    "M", "F", "F", "M", "F", "F", "F", "F", "M", "F",
    "M", "F", "F", "F", "F", "M", "M", "F", "M", "F",
    "M", "M", "F", "F", "M", "F", "F", "M", "F", "M",
    "F", "F", "M", "F", "F", "F", "M", "F", "F", "M",
    "M", "F", "M", "M", "F", "F", "M", "F", "M", "F",
    "F", "F", "M", "M", "F", "F", "M", "F", "M", "F",
    "M", "M", "F", "F", "M", "F", "M", "M", "F", "M",
    "F", "M", "F", "M", "F", "F", "M", "M", "F", "M",
    "M", "F", "M", "F", "M", "F", "F", "M", "M", "F"
  )
)
dados

# Contando homens manualmente
dadosM <- dados[dados$sexo == "M", ]
M <- nrow(dadosM)
propM <- M / nrow(dados)
percM <- round(propM, 2) * 100

# Contando mulheres manualmente
dadosF <- dados[dados$sexo == "F", ]
F_n <- nrow(dadosF)
propF <- F_n / nrow(dados)

# Proporção na amostra de tamanho 9
TA_M <- propM * 9
round(TA_M, 2) # ~4 homens
TA_F <- propF * 9
round(TA_F, 2) # ~5 mulheres
```

Tabela resumo da estratificação (convertida do LaTeX original da aula):

| SEXO | POPULAÇÃO | 10% | AMOSTRA |
| :---: | :---: | :---: | :---: |
| **M** | 40 | $\dfrac{10 \times 40}{100}$ | 4 |
| **F** | 50 | $\dfrac{10 \times 50}{100}$ | 5 |
| **Total** | **90** | — | **9** |

Usando funções nativas `table()` (frequências absolutas) e `prop.table()` (frequências relativas):

```r
table(dados$sexo)
100 * prop.table(table(dados$sexo))

# Sorteando as 5 mulheres e os 4 homens
alturasF <- dadosF$Altura
sample(alturasF, 5)

alturasH <- dadosM$Altura
sample(alturasH, 4)
```

> **Exercício proposto em aula:** Em uma escola existem 250 alunos, sendo 35 na 1ª série, 32 na 2ª série, 30 na 3ª série, 28 na 4ª série, 35 na 5ª série, 32 na 6ª série, 31 na 7ª série e 27 na 8ª série. Construa uma tabela com esses dados e encontre uma amostra de 40 alunos mantendo as proporções de alunos em cada série.

#### 2.3. Amostragem Sistemática

Aplica-se quando a população já se encontra ordenada (prontuários médicos, prédios de uma rua, linha de produção).

- **Exemplo 1:** Observar 1 item a cada 10 itens produzidos na linha de produção (ou a cada 10 minutos).
- **Exemplo 2:** Rua com 900 prédios, amostra desejada de 50 prédios. Como $\frac{900}{50} = 18$, sorteia-se ao acaso o primeiro prédio entre $1$ e $18$ e selecionam-se os demais periodicamente a cada $18$.

---

## 3. Tabelas e Séries Estatísticas

### Elementos de uma Tabela

Uma **tabela** é um quadro que resume um conjunto de observações, composta por:
- **Título:** responde *o quê? quando? onde?*
- **Cabeçalho:** parte superior que discrimina o conteúdo das colunas;
- **Coluna indicadora:** especifica o conteúdo das linhas;
- **Corpo:** conjunto de linhas e colunas com informações sobre a variável em estudo;
- **Linhas:** facilitam a leitura horizontal nos cruzamentos com as colunas;
- **Rodapé:** elementos complementares como **fonte**, **nota** e **chamada**.

```r
# Exemplo: Série Temporal
tabela <- data.frame(
  ANOS = c(1991, 1992, 1993, 1994, 1995),
  PRODUÇÃO = c(2.535, 2.666, 2.122, 3.750, 2.007)
)
tabela
```

**PRODUÇÃO DE CAFÉ — BRASIL 1991–1995** *(Fonte: IBGE)*

| ANOS | PRODUÇÃO (1.000 t) |
| :---: | :---: |
| 1991 | 2.535 |
| 1992 | 2.666 |
| 1993 | 2.122 |
| 1994 | 3.750 |
| 1995 | 2.007 |

### Classificação das Séries Estatísticas

Toda tabela que apresenta a distribuição de dados em função da **época (tempo)**, do **local (espaço)** ou da **espécie**:

1. **Séries Temporais (cronológicas, históricas ou marchas):** variação ao longo do tempo.
   ```r
   serie_temporal <- data.frame(
     Ano = c(2010, 2011, 2012, 2013),
     Populacao_milhoes = c(1.000, 1.050, 1.100, 1.150)
   )
   serie_temporal
   ```
2. **Séries Geográficas (espaciais, territoriais ou de localização):** variação conforme região/local.
   ```r
   serie_geografica <- data.frame(
     Estado = c("São Paulo", "Rio de Janeiro", "Minas Gerais", "Rio Grande do Norte"),
     Populacao_milhoes = c(44.000, 17.000, 21.000, 3.300)
   )
   serie_geografica
   ```
3. **Séries Específicas (ou categóricas):** dados organizados por categorias de uma variável qualitativa.
   ```r
   serie_especifica <- data.frame(
     Curso = c("Engenharia", "Medicina", "Direito"),
     Numero_de_Alunos = c(120, 80, 150)
   )
   serie_especifica
   ```
4. **Série de Frequências:** agrupa dados em intervalos ou classes com respectivas contagens.
   ```r
   serie_frequencia <- data.frame(
     Intervalo_de_Notas = c("0 - 2", "3 - 5", "6 - 8"),
     Frequencia = c(3, 10, 12)
   )
   serie_frequencia
   ```
5. **Séries Conjugadas (Tabela de Dupla Entrada):** combina duas ou mais ordens de classificação (horizontal e vertical), como série geográfico-temporal:
   ```r
   duplaentrada <- data.frame(
     REGIÕES = c("Norte", "Nordeste", "Sudeste", "Sul", "Centro-Oeste"),
     `1991` = c(342938, 1287813, 6234501, 1497315, 713357),
     `1992` = c(375658, 1379101, 6729467, 1608989, 778925),
     `1993` = c(403494, 1486649, 7231634, 1746232, 884822)
   )
   duplaentrada
   # knitr::kable(duplaentrada, caption = "1991 - 1993 / Fonte: IBGE")
   ```

---

## 4. Exploração Inicial e Distribuição de Frequências no R

### Primeira Exploração de um `data.frame`

```r
dim(dados)     # Dimensões: nº de linhas (observações) e nº de colunas (variáveis)
head(dados)    # Visualiza as 6 primeiras observações
str(dados)     # Verifica a estrutura e tipos das variáveis do conjunto de dados
summary(dados) # Resumo descritivo (mín, Q1, mediana, média, Q3, máx para numéricas)
```

### Dados Absolutos vs. Dados Relativos

- **Dados Absolutos:** valores exatos de contagem/medição.
- **Dados Relativos:** expressos como proporções, taxas ou porcentagens em relação ao total — essenciais para comparar grupos de tamanhos diferentes.

```r
# Dados Absolutos
dadosAbs <- data.frame(
  Curso = c("Engenharia", "Medicina", "Direito"),
  Numero_de_Alunos = c(120, 80, 150)
)

# Cálculo de Dados Relativos (%)
dadosR <- dadosAbs
dadosR$Porcentagem <- round((dadosAbs$Numero_de_Alunos / sum(dadosAbs$Numero_de_Alunos)) * 100, 2)
dadosR

# Comparação com outra instituição maior
dadosAbs2 <- data.frame(
  Curso = c("Engenharia", "Medicina", "Direito"),
  Numero_de_Alunos = c(200, 140, 260)
)
dadosR2 <- dadosAbs2
dadosR2$Porcentagem <- round((dadosAbs2$Numero_de_Alunos / sum(dadosAbs2$Numero_de_Alunos)) * 100, 2)
dadosR2
```

### Tipos de Distribuição de Frequências

1. **Frequência Simples / Absoluta ($F$):** contagem de ocorrências de cada valor ou classe.
2. **Frequência Relativa ($FR$):** $FR_i = \dfrac{F_i}{\sum F_i} \times 100$ (em %).
3. **Frequência Acumulada ($FA$):** soma acumulada até a classe atual via `cumsum(frequencia)`.
4. **Frequência Relativa Acumulada ($FRA$):** soma acumulada das frequências relativas via `cumsum(frequencia_relativa)`.

```r
# Exemplo completo de tabela de distribuição de frequências em classes (30 alunos)
notas <- c(2, 4, 6, 8, 10)
frequencia <- c(3, 5, 10, 7, 5)
frequencia_relativa <- frequencia / sum(frequencia) * 100
frequencia_acumulada <- cumsum(frequencia)
frequencia_relativa_acumulada <- cumsum(frequencia_relativa)

tabela_notas <- data.frame(
  `IN` = c("0-2", "2-4", "4-6", "6-8", "8-10"),
  `F` = frequencia,
  `FR. (%)` = frequencia_relativa,
  `FA` = frequencia_acumulada,
  `FRA (%)` = frequencia_relativa_acumulada
)
tabela_notas
```

---

## 5. Medidas de Tendência Central

 Conjunto de exemplo:

```r
dados_num <- c(10, 20, 20, 40, 50, 60, 70, 75, 90, 100)
```

### 5.1. Média Aritmética (`mean`)

Sensível a valores extremos (*outliers*):

$$M = \bar{x} = \frac{\sum_{i=1}^{m} x_i}{m}$$

```r
media <- mean(dados_num)
media
```

### 5.2. Mediana (`median`)

Valor que divide os dados ordenados em duas metades iguais (robusta a valores extremos):

```r
mediana <- median(dados_num)
mediana
```

### 5.3. Moda (função customizada em R)

Valor mais frequente (o R base não possui função nativa direta para moda estatística; usa-se função própria ou `table()`):

```r
moda <- function(x) {
  ux <- unique(x)
  ux[which.max(tabulate(match(x, ux)))]
}
moda(dados_num)
```

> **Atenção para dados multimodais ou amodais (ex.: AT Questão 5a):** A função acima retorna apenas o *primeiro* valor de frequência máxima (mesmo se todos aparecerem 1 vez só). Para verificar se realmente existe moda ou se há empate, convém inspecionar `tab <- table(x); tab[tab == max(tab)]` (se `max(tab) == 1`, a série é **amodal**!).

### Visualizando Média e Mediana em um Histograma

```r
hist(dados_num, breaks = 5, main = "Histograma com Medidas de Tendência Central",
     xlab = "Valores", col = "lightblue")
abline(v = mean(dados_num), col = "red", lwd = 2, lty = 2)
abline(v = median(dados_num), col = "blue", lwd = 2, lty = 2)
legend("topright", legend = c("Média", "Mediana"),
       col = c("red", "blue"), lty = 2, lwd = 2)
```

---

## 6. Medidas de Dispersão e Posição (Quartis)

### 6.1. Amplitude Total

$$Amp = x_{\max} - x_{\min}$$

```r
amplitude <- max(dados_num) - min(dados_num)
amplitude
```

### 6.2. Desvio-Padrão Amostral (`sd`)

$$s = \sqrt{\frac{\sum_{i=1}^{n} (x_i - \bar{x})^2}{n - 1}}$$

```r
desvio_padrao <- sd(dados_num)
desvio_padrao
```

### 6.3. Variância Amostral (`var`)

$$s^2 = \frac{\sum_{i=1}^{n} (x_i - \bar{x})^2}{n - 1}$$

```r
variancia <- var(dados_num)
variancia
```

### 6.4. Coeficiente de Variação ($CV$)

Medida de dispersão relativa (adimensional, expressa em porcentagem, apresentada no Exercício 4c):

$$CV = \frac{s}{\bar{x}} \times 100$$

```r
cv <- (sd(dados_num) / mean(dados_num)) * 100
cv
```

### 6.5. Quartis (`quantile`) e Intervalo Interquartílico ($IQR$)

Dividem o conjunto ordenado em quatro partes iguais (25% cada):
- **$Q_1$ (1º Quartil — 25%):** separa os 25% menores valores; posição teórica $\left(\frac{n+1}{4}\right)$.
- **$Q_2$ (2º Quartil — 50%):** coincide com a **Mediana**; posição teórica $\left(\frac{n+1}{2}\right)$.
- **$Q_3$ (3º Quartil — 75%):** separa os 75% menores dos 25% maiores; posição teórica $\left(\frac{3(n+1)}{4}\right)$.
- **Intervalo Interquartílico ($IQR$):** dispersão dos 50% centrais dos dados:
  $$IQR = Q_3 - Q_1$$

```r
quartis <- quantile(alturas)
quartis
```

---

## 7. Principais Tipos de Gráficos Estatísticos no R

1. **Gráfico de Barras (`barplot`):** compara quantidades/frequências entre **categorias** (variáveis qualitativas ou quantitativas discretas com poucos valores). As barras ficam separadas.
   ```r
   categorias <- c("Categoria A", "Categoria B", "Categoria C")
   valores <- c(10, 20, 30)
   barplot(valores, names.arg = categorias, col = "blue", main = "Gráfico de Barras")
   ```
2. **Gráfico de Setores / Pizza (`pie`):** mostra a proporção de cada categoria em relação ao todo.
   ```r
   valores <- c(40, 30, 20, 10)
   labels <- c("Produto A", "Produto B", "Produto C", "Produto D")
   pie(valores, labels = labels, main = "Gráfico de Pizza")
   ```
3. **Histograma (`hist`):** representa a distribuição de uma **variável numérica contínua** agrupada em intervalos contíguos (*bins* / classes), sem espaço entre barras adjacentes.
   ```r
   alturas_ex <- c(160, 165, 170, 172, 172, 180, 180, 180, 182, 185)
   hist(alturas_ex, main = "Histograma das Alturas", xlab = "Altura (cm)", col = "green")
   ```
4. **Boxplot (`boxplot`):** destaca mediana, quartis ($Q_1, Q_3$), limites adjacentes e possíveis *outliers*, evidenciando dispersão e assimetria.
   ```r
   salarios <- c(2000, 3000, 4000, 5000, 6000, 7000, 10000)
   boxplot(salarios, main = "Boxplot de Salários", ylab = "Salário", col = "red")
   ```
5. **Gráfico de Dispersão (`plot`):** relação conjunta entre duas variáveis numéricas.
   ```r
   altura <- c(150, 160, 165, 170, 180, 190, 200)
   peso <- c(50, 60, 70, 70, 80, 90, 120)
   plot(altura, peso, main = "Gráfico de Dispersão", xlab = "Altura", ylab = "Peso", col = "blue", pch = 19)
   ```
6. **Gráfico de Linhas (`plot(..., type = "o")`):** evolução ao longo do tempo (séries temporais).
   ```r
   meses <- c("Jan", "Fev", "Mar", "Abr", "Mai")
   vendas <- c(200, 300, 250, 400, 350)
   plot(1:5, vendas, type = "o", xaxt = "n", main = "Gráfico de Linhas", xlab = "Meses", ylab = "Vendas")
   axis(1, at = 1:5, labels = meses)
   ```

---

## 8. Exercícios de Fixação — Estatística Descritiva no R

> *Considere o objeto `dados` utilizado na aula, contendo `Altura` e `sexo` (90 indivíduos). Sempre apresente comando, resultado e breve interpretação.*

### Exercício 1 — Conhecendo o conjunto de dados
- **a)** Exiba o conjunto de dados `dados`.
- **b)** Determine o número de indivíduos presentes no conjunto de dados.
- **c)** Determine o número de variáveis presentes no conjunto de dados.
- **d)** Verifique a estrutura do objeto `dados`.
- **e)** Classifique as variáveis `Altura` e `sexo` quanto ao seu tipo.
- **f)** Exiba somente as 10 primeiras observações do conjunto de dados.

### Exercício 2 — Trabalhando com a variável `sexo`
- **a)** Construa uma tabela contendo as frequências absolutas da variável `sexo` (`table(dados$sexo)`).
- **b)** Determine as frequências relativas (`prop.table(table(dados$sexo))`).
- **c)** Apresente as frequências relativas em porcentagem (`100 * prop.table(...)`).
- **d)** Qual categoria apresenta a maior frequência?
- **e)** Quantos indivíduos pertencem a cada categoria?
- **f)** Escreva uma frase interpretando os resultados obtidos.

### Exercício 3 — Trabalhando com a variável `Altura`
- **a)** Determine a menor e a maior altura observadas.
- **b)** Calcule a amplitude total das alturas ($A = x_{\max} - x_{\min}$).
- **c)** Calcule a altura média.
- **d)** Determine a mediana das alturas.
- **e)** Construa uma tabela de frequências das alturas e, a partir dela, identifique a moda.
- **f)** Compare média, mediana e moda. Esses valores são iguais? O que você observa?

### Exercício 4 — Medidas de dispersão
- **a)** Calcule a variância das alturas.
- **b)** Calcule o desvio-padrão.
- **c)** Calcule o coeficiente de variação: $CV = \frac{s}{\bar{x}} \times 100$.
- **d)** Interprete o valor encontrado para o coeficiente de variação.

### Exercício 5 — Quartis
Utilize `quantile()` para determinar os quartis das alturas:
- **a)** Identifique os valores de $Q_1$, $Q_2$ e $Q_3$.
- **b)** Compare $Q_2$ com a mediana obtida no Exercício 3.
- **c)** Aproximadamente qual porcentagem dos indivíduos possui altura menor ou igual a $Q_1$?
- **d)** Aproximadamente qual porcentagem dos indivíduos possui altura entre $Q_1$ e $Q_3$?

### Exercício 6 — Selecionando informações no banco de dados
- **a)** Selecione os indivíduos com altura maior que 1,70 m.
- **b)** Determine quantos indivíduos possuem altura maior que 1,70 m.
- **c)** Determine a proporção de indivíduos com altura maior que 1,70 m.
- **d)** Selecione os indivíduos com altura entre 1,60 m e 1,80 m.
- **e)** Determine quantos indivíduos pertencem a esse intervalo.

### Exercício 7 — Representações gráficas
- **a)** Construa um gráfico de barras para representar a distribuição da variável `sexo`.
- **b)** Construa um histograma para representar a distribuição das alturas.
- **c)** Construa um boxplot para a variável `Altura`.
- **d)** Explique por que o gráfico de barras é adequado para representar a variável `sexo`, enquanto o histograma é adequado para representar a variável `Altura`.
- **e)** Observando o histograma e o boxplot, escreva duas características que você identifica na distribuição das alturas.

### Exercício 8 — Síntese da análise descritiva
Escreva um pequeno parágrafo com interpretação estatística contendo: número de indivíduos analisados, distribuição segundo `sexo`, altura média e mediana, uma medida de variabilidade das alturas e uma característica observada nos gráficos.

### Exercício 9 — Relatório no R Markdown
Organize os resultados em documento `.Rmd` e gere o `.pdf` via botão **Knit** contendo: título, nome(s), identificação de cada exercício, comandos, resultados, tabelas/gráficos e interpretações.
