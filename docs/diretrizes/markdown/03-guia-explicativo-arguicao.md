# Guia de Estudo e Preparação para Arguição Oral (AT)

Este guia resume o raciocínio e os comandos do relatório final ([AT_Estatistica_Descritiva.Rmd](../../../trabalho/AT_Estatistica_Descritiva.Rmd)), para que todos os integrantes saibam explicar qualquer ponto caso a Profa. Renata peça arguição oral. Ele segue a versão **final** do relatório. Se o texto do relatório mudar, atualize aqui também.

---

## Como regerar o PDF e o que enviar

1. Edite só os arquivos de `trabalho/questoes/` (um por questão). O `trabalho/AT_Estatistica_Descritiva.Rmd` é gerado automaticamente.
2. Para montar o `.Rmd` e gerar o PDF, rode na raiz do repositório:
   ```bash
   ./scripts/compilar.sh
   ```
   (Também dá para abrir o `.Rmd` no RStudio e clicar em **Knit**.)
3. **Arquivos da entrega** (em `entrega/AT_Estatistica/` e no zip `entrega/AT_Estatistica.zip`):
   - `AT_Estatistica_Descritiva.pdf`: o relatório;
   - `AT_Estatistica_Descritiva.Rmd` e `dados-bussab.txt`: arquivos para reproduzir a análise. Precisam ficar na mesma pasta.

---

## Comandos que NÃO foram vistos em sala (todos precisam saber explicar)

O enunciado manda priorizar os comandos das aulas. Estes são os que o relatório usa e que **não aparecem** nos Rmd da professora. Cada um precisa ser explicado com as próprias palavras.

| Comando | Onde | O que faz | Fonte |
|---|---|---|---|
| `read.table(..., header = FALSE)` | Q1a | Lê o arquivo de texto. `header = FALSE` porque não há linha de título | A apostila do Itano mostra o `read.csv()` com `header`, que é parecido |
| `colnames()` | Q1c | Dá nomes às colunas | Sem fonte nas aulas |
| `as.character()` | Q1c | Transforma o identificador em texto, para não entrar em conta de média | Sem fonte nas aulas |
| `factor(..., levels, labels, ordered)` | Q1d | Marca a coluna como categórica e fixa a ordem e os nomes | A apostila só mostra o `as.factor()` |
| `cut()` | Q3b | Separa os salários em classes | Apostila do Itano, com os mesmos dados |
| `c()` dentro do `data.frame()` | Q2d e Q3c | Faz a tabela de frequências entrar como uma coluna | Sem fonte (uso do `c()`) |
| `ylim` e `~` no `boxplot()` | Q4a e Q4e | Limite do eixo vertical e boxplot por grupo | Apostila do Itano |
| `right = FALSE` no `hist()` | Q4c | Intervalos fechados à esquerda, como no `cut()` | Não está nas aulas nem na apostila para o histograma |
| `probs` no `quantile()` | Q5b e Q6b | Pede percentis além dos quartis | Não está nas aulas; o relatório diz que foi descoberto com ajuda de IA |
| `as.numeric()` | Q6b | Tira o nome (`25%`, `75%`) do resultado do `quantile()` | Aparece uma vez na aula de Introdução |

---

## Resumo questão por questão

### Questão 1: importação, tipos e idade fracionária
- **Por que `header = FALSE`?** O arquivo começa direto nos dados do funcionário 1, sem linha de título. Os campos são separados por tabulações, e o `read.table()` lê sem precisar indicar o separador.
- **Por que 36 observações e 8 variáveis?** Os 36 funcionários são as linhas. Das 8 colunas, uma é só o identificador.
- **Por que o `Funcionario` virou `as.character()`?** O `1` a `36` só identifica o funcionário, como uma matrícula. Média do número do funcionário não faz sentido.
- **Natureza de cada variável:** `Estado_Civil` e `Regiao` são qualitativas nominais, `Grau_Instrucao` é qualitativa ordinal, `Filhos` é quantitativa discreta (contagem) e `Salario` e a idade são quantitativas contínuas.
- **Por que `factor()`?** O R importa textos como `chr`. Converter diz que são categorias. No `Grau_Instrucao`, o `ordered = TRUE` guarda a ordem 1o Grau < 2o Grau < Superior.
- **Idade fracionária:** 1 ano tem 12 meses, então `Idade_Anos + Idade_Meses / 12`. Exemplo: 26 anos e 3 meses = 26 + 3/12 = 26,25.
- **Diferença entre o Excel e o `.txt`:** na planilha, os 16 solteiros estão sem resposta em `Filhos`. No `.txt`, estão com `0`. Usamos o `.txt` porque o enunciado pede.

### Questão 2: tabelas de frequências
- **Comandos:** `table()` (frequência absoluta), `prop.table()` (relativa), `100 * prop.table()` (porcentagem) e `cumsum()` (acumulada), com `round()` para arredondar.
- **Categorias modais:** Casado (20 funcionários, 55,56%), 2o Grau (18, 50,00%) e Outra região (13, 36,11%). Achamos a maior frequência com `max()` e conferimos nas tabelas a que categoria ela pertence.
- **Filhos:** 20 funcionários com 0 filhos (55,56%), 5 com 1, 7 com 2, 3 com 3 e 1 com 5. Ninguém tem 4. Dos 20 com 0 filhos, 16 são os solteiros que estão com `0` no arquivo.
- **Quando a frequência acumulada faz sentido?** Só quando há ordem. Em `Filhos` (32 funcionários, ou 88,89%, têm até 2 filhos) e em `Grau_Instrucao` (30, ou 83,33%, têm até o 2o Grau) faz sentido. Em `Estado_Civil` e `Regiao` não faz, porque não existe "menor ou igual a Interior".

### Questão 3: agrupamento de salário em classes
- **Amplitude total:** 23,30 − 4,00 = 19,30 salários mínimos.
- **Por que 5 classes de amplitude 4?** Como referência usamos a raiz de n: √36 = 6 classes. Escolhemos 5, porque 19,30 / 5 = 3,86, arredondado para 4, e assim os limites ficam inteiros (4, 8, 12, 16, 20 e 24) e cobrem o maior salário (23,30).
- **O que o `cut()` faz?** Separa os salários nas classes. `breaks` são os limites, `labels` os nomes e `right = FALSE` deixa o intervalo fechado à esquerda: o 8,00 entra na classe 8 ⊢ 12. O `table()` conta quantos há em cada classe: 10, 12, 8, 5 e 1.
- **Como calculamos FR, FA e FRA?** `FR` é a frequência dividida pelo total (`sum()`), vezes 100. `FA` e `FRA` vêm do `cumsum()`.
- **Proporção nas duas primeiras classes:** (10 + 12) / 36 = 0,6111, ou 61,11%.
- **O que se ganha e se perde ao agrupar?** Ganha-se uma visão da distribuição (a classe 8 ⊢ 12 é a mais frequente e o número de pessoas cai nas classes de salário mais alto). Perdem-se os salários exatos, e a média só pode ser calculada de forma aproximada.

### Questão 4: gráficos
- **Funções:** `barplot()`, `pie()`, `hist()` e `boxplot()` (simples e com `~`).
- **Por que `right = FALSE` no histograma?** Para os intervalos serem iguais aos da Q3. Sem ele, o salário 12,00 cairia em outra classe e as barras não bateriam com a tabela.
- **Interpretação:** o 2o Grau é o maior grupo (18). A divisão entre casados (55,56%) e solteiros (44,44%) é quase meio a meio. Nos boxplots, a mediana do Superior fica acima da caixa inteira do 2o Grau.
- **Diferença entre gráfico de barras e histograma:** barras são para variáveis qualitativas e ficam separadas. O histograma é para variável quantitativa contínua em classes e fica com as barras coladas, porque uma classe começa onde a outra termina.

### Questão 5: medidas de posição e tendência central
- **Por que Salário não tem moda?** `max(table(dados$Salario))` dá 1, então nenhum salário se repete: a distribuição é amodal.
- **Média e mediana:** 11,1222 e 10,165 salários mínimos. A mediana é a média dos valores nas posições 18 e 19 (9,80 e 10,53).
- **Quantis:** Q1 = 7,5525, Q3 = 14,06, P10 = 5,995 e P90 = 16,935. O método é o padrão do R. Exemplo do Q1: com 36 salários, ele fica na posição 9,75, a 75% do caminho entre o 9º salário (7,44) e o 10º (7,59), ou seja, 7,44 + 0,75 × (7,59 − 7,44) = 7,5525.
- **Média ponderada:** cada ponto médio entra na conta tantas vezes quanto o número de funcionários da classe: (6×10 + 10×12 + 14×8 + 18×5 + 22×1) / 36 = 404 / 36 = 11,2222.
- **Por que deu diferente da média original?** Na tabela agrupada, cada salário é trocado pelo ponto médio da classe. A diferença é pequena (0,10, menos de 1%).
- **Média ou mediana?** A média (11,12) é puxada para cima pelos salários altos (18,75, 19,40 e 23,30). 21 dos 36 funcionários (58,33%) ganham menos que a média, então a mediana representa melhor o salário comum.

### Questão 6: dispersão e *outliers*
- **Resultados:** amplitude 19,30, variância 21,0448, desvio-padrão 4,5875 e coeficiente de variação 41,25%.
- **Coeficiente de variação:** CV = desvio-padrão / média × 100 = 4,5875 / 11,1222 × 100. O desvio-padrão é mais de um terço da média, então os salários variam bastante.
- **Variância e desvio-padrão amostrais:** o `var()` e o `sd()` do R já dividem por n − 1.
- **Critério de *outliers*:** IQR = Q3 − Q1 = 14,06 − 7,5525 = 6,5075. Limites: Q1 − 1,5 × IQR = −2,20875 e Q3 + 1,5 × IQR = 23,82125. Todos os salários (4,00 a 23,30) ficam dentro, então não há *outliers*, o que combina com o boxplot sem pontos isolados.

### Questão 7: escore padronizado (*Z-score*)
- **Fórmula:** Z = (salário − média) / desvio-padrão. Mostra quantos desvios-padrão o salário está acima (Z > 0) ou abaixo (Z < 0) da média. O R faz a conta para os 36 salários de uma vez.
- **Coluna nova:** `dados$Z_Salario <- escore_z`. A tabela passa a ter 10 colunas, porque a Q1e já tinha criado a `Idade_Completa`.
- **Extremos:** o funcionário 36 tem o maior Z (+2,65) e o funcionário 1 tem o menor (−1,55). Quem tem o maior salário tem o maior Z, porque o desvio-padrão é o mesmo para todos.
- **Contagens:** 7 funcionários têm Z > 1 e 5 têm Z < −1. Os outros 24 ficam a menos de 1 desvio-padrão da média.
- **Sinais:** 15 funcionários têm Z positivo (ganham acima da média), 21 têm Z negativo e ninguém tem Z = 0. Há mais negativos porque poucos salários altos puxam a média para cima.

### Questão 8: salário por grau de instrução
- **Como separamos os grupos?** Com filtro lógico: `dados$Salario[dados$Grau_Instrucao == "1o Grau"]` (e igual para os outros), aplicando `mean()`, `median()` e `sd()`.
- **Resultados:**

  | Grau | n | Média | Mediana | Desvio-padrão |
  |---|---|---|---|---|
  | 1o Grau | 12 | 7,84 | 7,125 | 2,96 |
  | 2o Grau | 18 | 11,53 | 10,91 | 3,72 |
  | Superior | 6 | 16,48 | 16,74 | 4,50 |

- **Maior média e maior dispersão absoluta:** o Superior, nos dois casos. Em porcentagem da média o coeficiente de variação cai (37,7% no 1o Grau e 27,3% no Superior).
- **Comparação com os boxplots:** as medianas e as médias sobem com a escolaridade. No 1o e no 2o Grau a média fica acima da mediana, e no Superior a mediana fica um pouco acima da média. Não há *outliers* nos grupos.
- **Por que não podemos afirmar causalidade?** Porque a análise é só descritiva e mostra uma associação entre escolaridade e salário. Cargo, idade, experiência e tempo de empresa também podem explicar as diferenças.

---

## Sobre o uso de IA

O enunciado diz que ferramentas de IA podem ser usadas como auxílio, **identificando os procedimentos empregados**, mas que se deve priorizar os comandos vistos em sala. O relatório faz duas menções a IA (Q1e, sobre as fórmulas em LaTeX, e Q5b, sobre o `probs`). Cada integrante deve conseguir explicar **qualquer** comando do relatório sem depender dele, e conferir se as menções do relatório refletem o que o grupo realmente fez.
