---
titulo: "Aula 01: Introdução ao R e Probabilidade no R"
autora: "Profa. Renata Mendonça — IME/UFG"
data_aula: "05/10/2026"
arquivo_origem: "../../conteudo-aulas/Introduo_ao_R_e_Probabilidade_no_R_05-10-2026.Rmd"
tipo_origem: "R Markdown (.Rmd)"
topicos:
  - operações aritméticas e atribuição no R
  - vetores, matrizes e data.frames
  - média simples e ponderada (mean, weighted.mean) e condicional (ifelse)
  - manipulação de datas (as.Date, difftime)
  - análise combinatória (arranjos, arranjos com repetição, permutações, combinações)
  - probabilidade clássica com filtros em data.frame (união e interseção)
  - lista de 8 exercícios de fixação
---

# Aula 01 — Introdução ao R e Probabilidade no R

> **Fonte original:** `conteudo-aulas/Introduo_ao_R_e_Probabilidade_no_R_05-10-2026.Rmd`  
> **Docente:** Renata Mendonça — IME/UFG  
> **Sugestão de pesquisa indicada na aula:** https://www.est.ufmg.br/~monitoria/Material/ApostilaR/IntroducaoR1.html

---

## Parte 1: Tutorial Básico de R

1. **Introdução ao R:** R é uma linguagem de programação poderosa usada principalmente para análise estatística e gráficos. É amplamente utilizado em ciência de dados, pesquisa e desenvolvimento, e em muitas outras áreas.
2. **Instalação:** Para começar, você precisa instalar o R e, opcionalmente, o RStudio, que é uma interface gráfica mais amigável.

### Operações Básicas

#### Calculadora simples

```r
2 + 3   # Adição
4 * 5   # Multiplicação
10 / 2  # Divisão
5^2     # Exponenciação
```

#### Atribuição de variáveis (`<-`)

Use `<-` para atribuir valores a variáveis:

```r
x <- 20
y <- 10

z <- x + y # z recebe a soma de x e y (30; no comentário original consta 15)
z

w <- x^2 + 2*x*z - (y - z)^3
print(w)
```

### Vetores

Um vetor é uma sequência de elementos do mesmo tipo:

```r
vetor <- c(1, 2, 3, 4, 5) # Criando um vetor
print(vetor)
```

#### Operações com vetores

```r
soma_vetor <- sum(vetor)   # Soma dos elementos
soma_vetor

media_vetor <- mean(vetor) # Média dos elementos
media_vetor
```

### Matrizes

Matrizes são estruturas bidimensionais (linhas e colunas):

```r
# Criando uma matriz 2x3
matriz <- matrix(1:6, nrow = 2, ncol = 3)
matriz
```

#### Acessando elementos da matriz

```r
elemento <- matriz[1, 2] # Primeiro elemento da segunda coluna
elemento
```

### Data Frames

Data frames são tabelas onde cada coluna pode conter diferentes tipos de dados:

```r
# Criando um data frame
dados <- data.frame(
  Nome = c(
    "Eduarda", "Bruno", "Emílio", "Patrícia", "Maria Eduarda",
    "Maria Eduarda Torres", "Andressa", "Vitória", "Henrique", "Suellen",
    "Thaynara", "Marcos", "Dalton", "Júlia", "Ana Beatriz",
    "Ana Beatriz Fernandes", "João Neto", "Weber"
  ),
  Idade = c(19, 21, 42, 27, 20, 19, 25, 23, 22, 19, 19, 21, 21, 19, 21, 20, 21, 35),
  Altura = c(1.67, 1.70, 1.74, 1.55, 1.65, 1.75, 1.65, 1.70, 1.75, 1.53, 1.56, 1.80, 1.90, 1.65, 1.65, 1.71, 1.69, 1.79),
  Pet = c(1, 1, 1, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 1, 0, 0, 1, 0)
)
dados
```

```r
# Contando número de linhas
n_dados <- nrow(dados)
n_dados
```

#### Acessando colunas (`$`)

```r
idades <- dados$Idade # Retorna a coluna 'Idade'
idades

media_idade <- mean(dados$Idade)
media_idade
```

### Função para calcular notas dessa turma (`weighted.mean` e `ifelse`)

```r
notas <- c(5, 6.5, 6.5)  # definindo as notas do sujeito
pesos <- c(4, 5, 6)      # os pesos das unidades

media_parcial <- weighted.mean(notas, pesos) # calculando a média ponderada
mean(notas)

cat("A sua média parcial é", media_parcial)   # imprimindo o resultado
```

#### Usando a função `ifelse`

```r
ifelse(media_parcial >= 6.0, "Aprovado", "Reprovado")
```

### Exemplo: Calcular a Idade em Anos, Meses e Dias

```r
# Passo 1: Definir a data de nascimento
data_nascimento <- as.Date("1997-05-14") # Substitua com a data de nascimento desejada

# Passo 2: Calcular a diferença em dias entre a data de nascimento e a data atual
data_atual <- Sys.Date()
diferenca_dias <- as.numeric(difftime(data_atual, data_nascimento, units = "days"))

# Passo 3: Calcular os anos
anos <- floor(diferenca_dias / 365)
resto_dias <- diferenca_dias %% 365

# Passo 4: Calcular os meses
meses <- floor(resto_dias / 30)
dias <- resto_dias %% 30

# Exibir o resultado
cat("Idade: ", anos, "anos,", meses, "meses e", dias, "dias\n")
```

---

## Parte 2: Tutorial Básico de R para Probabilidade e Estatística

### 1. Arranjos Simples

$$A_{n,k} = \frac{n!}{(n-k)!}$$

```r
arranjos <- function(n, k) {
  return(factorial(n) / factorial(n - k))
}
arranjos
```

**Exemplo:** Calcular o número de arranjos de $k$ elementos de um conjunto de $n$ elementos:

```r
n <- 5
k <- 4
arranjos_nk <- arranjos(n, k)
print(paste("Número de arranjos de k elementos de um conjunto de n:", arranjos_nk))
```

### 2. Arranjos com Repetição

$$AR_{n,k} = n^k$$

```r
arranjos_repeticao <- function(n, k) {
  return(n^k)
}
```

**Exemplo:**

```r
arranjos_repeticao_nk <- arranjos_repeticao(n, k)
print(paste("Número de arranjos com repetição para k posições e n elementos:", arranjos_repeticao_nk))
```

### 3. Permutações

$$P_n = n!$$

```r
permutacoes <- function(n) {
  return(factorial(n))
}
```

**Exemplo:**

```r
permutacoes_n <- permutacoes(n)
print(paste("Número de permutações de n elementos:", permutacoes_n))
```

### 4. Combinações

$$C_{n,k} = \frac{n!}{k!(n-k)!}$$

```r
combinacoes <- function(n, k) {
  return(factorial(n) / (factorial(k) * factorial(n - k)))
}
```

**Exemplo:**

```r
combinacoes_nk <- combinacoes(n, k)
print(paste("Número de combinações de k elementos de um conjunto de n:", combinacoes_nk))
```

---

## Parte 3: Probabilidade no R (usando `dados`)

### Q1 — Calcule a probabilidade de uma pessoa escolhida ao acaso ter mais que 22 anos

```r
# A: idade maior que 22 anos
A <- dados[dados$Idade > 22, ]
A

# Número de elementos de A
n_A <- nrow(A)
n_A

# Calculando P(A)
p_A <- n_A / n_dados # número de elementos de A sobre o número de elementos total
p_A
```

### Q2 — Calcule a probabilidade de uma pessoa escolhida ao acaso ter menos que 1.70 (ou 1.65 no código) de altura

> **Nota sobre o arquivo original:** O título da questão menciona `1.70`, porém o código implementado em aula define o evento $B$ com `< 1.65` (mantido na questão seguinte).

```r
# B: altura menor que 1.65
B <- dados[dados$Altura < 1.65, ]
B

n_B <- nrow(B)
n_B

p_B <- n_B / n_dados
p_B
```

### Q3 (Para casa) — Determine a probabilidade da união $P(A \cup B)$

Sabendo que $P(A \cup B) = P(A) + P(B) - P(A \cap B)$:

```r
# Interseção A e B (operador &)
AiB <- dados[dados$Idade > 22 & dados$Altura < 1.65, ]
AiB

n_AiB <- nrow(AiB)
pAiB <- n_AiB / n_dados
pAiB

# Pela fórmula da união
pAuB <- p_A + p_B - pAiB
pAuB

# Diretamente pelo operador OU (|)
AuB <- dados[dados$Idade > 22 | dados$Altura < 1.65, ]
AuB

nAuB <- nrow(AuB)
p_AuB <- nAuB / n_dados
p_AuB
```

#### Outros objetos auxiliares criados ao final da aula

```r
pA1 <- 2/3

dados1 <- data.frame(A1 = c(10, 20), A2 = c(8, 22), A3 = c(12, 18))
dados1

dados2 <- data.frame(H = c(10, 8, 12), M = c(20, 22, 18))
dados2
```

---

## Parte 4: Exercícios de Fixação — Introdução ao R e Probabilidade

**Curso:** Probabilidade e Estatística — Engenharia de Software e Sistemas de Informação  
**Objetivo:** Praticar os comandos básicos do R, criação e manipulação de vetores, matrizes e *data frames*, além de utilizar o R para resolver problemas elementares de probabilidade. Ao final, a atividade deverá ser organizada em um documento R Markdown e convertida para PDF.

### Exercício 1 — R como calculadora e expressões algébricas

Utilize o R como uma calculadora para determinar o valor das expressões abaixo. Para cada item, escreva a expressão em um *chunk* e deixe o R apresentar o resultado.

- **a)** $15 + 8 \times 3$
- **b)** $\dfrac{25 - 7}{3}$
- **c)** $4^3 + \sqrt{81}$
- **d)** $\sqrt{144} + 2(5^2) - 10$
- **e)** $\dfrac{3^4 - 5^2}{7}$

Em seguida, atribua os valores $x = 4$, $y = -2$ e $z = 3$ e utilize os objetos `x`, `y` e `z` para calcular:

$$w = x^2 + 2xy - z^3$$

### Exercício 2 — Operações com vetores

Crie no R o vetor:

```r
notas <- c(7.5, 6.0, 8.5, 9.0, 5.5, 7.0, 8.0, 6.5)
```

Utilizando comandos do R, determine:

- **a)** o número de elementos do vetor;
- **b)** a terceira nota;
- **c)** a soma das notas;
- **d)** a média das notas;
- **e)** a maior e a menor nota;
- **f)** quantas notas são maiores ou iguais a 7,0;
- **g)** a proporção de notas maiores ou iguais a 7,0.

> **Observação:** procure utilizar funções como `length()`, `sum()`, `mean()`, `max()` e `min()`.

### Exercício 3 — Construindo uma matriz

Considere os números de acessos a três sistemas (`A`, `B` e `C`) em três períodos:

| Período | A | B | C |
| :---: | :---: | :---: | :---: |
| **1** | 12 | 18 | 15 |
| **2** | 20 | 16 | 22 |
| **3** | 25 | 21 | 24 |

- **a)** Construa essa matriz no R utilizando `matrix()`.
- **b)** Exiba o elemento da segunda linha e terceira coluna.
- **c)** Calcule a soma de todos os elementos da matriz.
- **d)** Utilize `dim()` para descobrir suas dimensões.
- **e)** Calcule a média de todos os valores armazenados na matriz.

### Exercício 4 — Construindo uma tabela de dados (`data.frame`)

Crie um `data.frame` denominado `alunos` contendo os dados:

| Aluno | Idade | Nota | Estuda_R |
| :--- | ---: | ---: | ---: |
| Ana | 19 | 8.0 | 1 |
| Bruno | 22 | 6.5 | 0 |
| Carlos | 20 | 7.5 | 1 |
| Daniela | 21 | 9.0 | 1 |
| Eduardo | 23 | 5.5 | 0 |
| Fernanda | 20 | 8.5 | 1 |
| Gabriel | 24 | 7.0 | 0 |
| Helena | 19 | 9.5 | 1 |

Depois de construir o *data frame*:

- **a)** exiba a tabela completa;
- **b)** utilize `str()` para verificar sua estrutura;
- **c)** determine o número de linhas e de colunas;
- **d)** extraia apenas a coluna `Nota`;
- **e)** calcule a média das notas;
- **f)** selecione somente os alunos com nota maior ou igual a 7;
- **g)** selecione somente os alunos com idade maior que 20 anos.

*(Esses comandos reproduzem o tipo de manipulação feita na aula com `dados$Idade` e condições dentro de `dados[ , ]`.)*

### Exercício 5 — Construindo uma tabela de frequências

Ainda utilizando o objeto `alunos`, considere a variável `Estuda_R`, em que:
- `1` = já havia estudado R anteriormente;
- `0` = nunca havia estudado R.

- **a)** Utilize o comando `table(alunos$Estuda_R)` e interprete o resultado.
- **b)** Utilize `prop.table(table(alunos$Estuda_R))` para obter as frequências relativas.
- **c)** Qual é a proporção de alunos que já havia estudado R?
- **d)** Multiplique o resultado do item anterior por 100 e apresente-o como porcentagem.

### Exercício 6 — R e Probabilidade

Considere que um dos oito alunos do *data frame* `alunos` seja selecionado aleatoriamente. Defina os eventos:

$$A = \{\text{o aluno possui nota maior ou igual a 7}\} \qquad \text{e} \qquad B = \{\text{o aluno possui idade maior que 20 anos}\}$$

Utilizando o R:

- **a)** construa um novo *data frame* contendo somente os elementos de $A$;
- **b)** determine $n(A)$ e calcule $P(A)$;
- **c)** construa um novo *data frame* contendo somente os elementos de $B$;
- **d)** determine $n(B)$ e calcule $P(B)$;
- **e)** determine os alunos pertencentes a $A \cap B$ e calcule $P(A \cap B)$;
- **f)** utilizando $P(A \cup B) = P(A) + P(B) - P(A \cap B)$, calcule $P(A \cup B)$;
- **g)** utilize agora o operador `|` do R para selecionar diretamente os elementos de $A \cup B$. Compare o resultado com o item anterior.

### Exercício 7 — Contagem e Probabilidade

Uma senha é formada por **3 algarismos distintos**, escolhidos entre os algarismos de 0 a 9.

- **a)** Crie no R uma função para calcular o número de arranjos de $n$ elementos tomados $k$ a $k$.
- **b)** Utilize sua função para determinar quantas senhas podem ser formadas.
- **c)** Quantas dessas senhas começam pelo algarismo 5?
- **d)** Se uma das senhas possíveis for escolhida ao acaso, qual é a probabilidade de ela começar por 5?

### Exercício 8 — Construindo seu primeiro relatório em R Markdown

Crie um novo documento no RStudio utilizando **File → New File → R Markdown**:

1. Coloque como título **"Lista de Exercícios — Introdução ao R e Probabilidade"**;
2. Informe seu nome;
3. Crie uma seção para cada exercício usando títulos como `## Exercício 1`;
4. Escreva as respostas explicativas como **texto normal**;
5. Coloque os comandos do R dentro de *chunks*;
6. Faça com que os resultados dos comandos apareçam no documento;
7. Escreva pelo menos uma expressão matemática utilizando a sintaxe do R Markdown, por exemplo: `$P(A)=\frac{n(A)}{n(\Omega)}$`;
8. Salve o arquivo com a extensão `.Rmd`;
9. Gere a versão final em **PDF** utilizando o botão **Knit** (gerando os dois arquivos: `.Rmd` e `.pdf`).
