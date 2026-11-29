# Guia de Estudo e Preparação para Arguição Oral (AT)

Este documento explica **de forma direta** o raciocínio e os comandos utilizados em [AT_Estatistica_Descritiva.Rmd](../../trabalho/AT_Estatistica_Descritiva.Rmd), para que todos os integrantes do grupo saibam explicar qualquer ponto caso a Profa. Renata solicite arguição oral.

---

## Como Atualizar os Nomes do Grupo e Regerar o PDF

1. Abra `trabalho/AT_Estatistica_Descritiva.Rmd` e edite o bloco `author:` no topo (linhas 4–6) colocando os nomes completos dos integrantes e o curso (*Engenharia de Software* ou *Sistemas de Informação*).
2. Para regerar o PDF pelo terminal (sem precisar abrir o RStudio), rode na raiz do repositório:
   ```bash
   ./scripts/compilar.sh
   ```
   *(Ou `python3 scripts/compilar_pdf.py` diretamente. Esse script executa todos os chunks no R real da máquina e compila o PDF via `rmarkdown::render`. Se preferir abrir no RStudio, também pode clicar normalmente em **Knit**).*
3. **Arquivos para enviar no SIGAA:**
   - `trabalho/AT_Estatistica_Descritiva.pdf` (relatório final);
   - Arquivos auxiliares para reprodução: `trabalho/AT_Estatistica_Descritiva.Rmd` e `trabalho/dados-bussab.txt`.

---

## Resumo Questão por Questão (O que a professora pode perguntar)

### Questão 1 — Importação, Tipos e Idade Fracionária
- **Por que `read.table("dados-bussab.txt", header = FALSE)`?**  
  Porque o arquivo `dados-bussab.txt` começa direto nos dados do funcionário 1 (não tem linha de título) e separa os campos com espaços/tabulações.
- **Por que transformar `Funcionario` em `as.character()`?**  
  Porque o número `1` a `36` é apenas um **identificador** (como matrícula ou CPF); não faz sentido calcular "média do número do funcionário".
- **Por que converter `Estado_Civil`, `Grau_Instrucao` e `Regiao` com `factor()`?**  
  O R importa textos como `chr` (*character*). Converter para `factor` diz ao R que são **variáveis categóricas** (qualitativas). No caso de `Grau_Instrucao`, usamos `ordered = TRUE` porque é **qualitativa ordinal** (*1º Grau < 2º Grau < Superior*).
- **Como foi calculada a idade fracionária (`Idade_Completa`)?**  
  Como 1 ano tem 12 meses, dividimos os meses excedentes por 12 e somamos aos anos completos: `Idade_Anos + (Idade_Meses / 12)`. Exemplo: 26 anos e 3 meses $= 26 + 3/12 = 26,25$ anos.

### Questão 2 — Tabelas de Frequências e Frequência Acumulada
- **Comandos usados (todos das Aulas 01 e 02):** `table()` (frequência absoluta), `prop.table()` (frequência relativa), `100 * prop.table()` (porcentagem) e `cumsum()` (frequência acumulada).
- **Modas encontradas:** Casado (55,56%), 2º Grau (50,00%) e Outra região (36,11%). Em `Filhos`, o valor modal no `.txt` é `0` (20 ocorrências, sendo 16 solteiros preenchidos com `0` no arquivo e 4 casados sem filhos).
- **Pergunta clássica de arguição — Quando faz sentido usar frequência acumulada?**  
  Apenas quando há **ordem natural** nos valores: faz sentido em **quantitativas** (`Filhos`: "88,89% têm até 2 filhos") e em **qualitativas ordinais** (`Grau_Instrucao`: "83,33% estudaram no máximo até o 2º Grau"). **Não faz sentido** em qualitativas nominais (`Estado_Civil` e `Regiao`), pois não existe "menor ou igual a Interior".

### Questão 3 — Agrupamento de Salário em Classes
- **Por que 5 classes de amplitude 4 (`4 |- 8` até `20 |- 24`)?**  
  A amplitude total é $23,30 - 4,00 = 19,30$ SM. Pela Regra de Sturges ($1 + 3,322 \log_{10}(36) \approx 6,17$) sugere-se cerca de 5 a 6 classes. Com $k = 5$, $19,30 / 5 = 3,86 \approx 4$ SM de amplitude, gerando limites inteiros de `4` a `24` sem deixar nenhuma classe vazia no final.
- **O que faz `right = FALSE` no `cut()`?**  
  Deixa o intervalo **fechado à esquerda e aberto à direita** `[a, b)`, que é a notação `4 |- 8` (entra o 4,00; o 8,00 já entra na classe seguinte `8 |- 12`).
- **O que se ganha e o que se perde ao agrupar?**  
  Ganha-se visão clara do formato da distribuição (concentração de 61,11% abaixo de 12 SM e cauda à direita); perdem-se os valores individuais exatos de cada trabalhador.

### Questão 4 — Gráficos e Diferença entre Barras e Histograma
- **Comandos usados (Aula 02):** `barplot()`, `pie()`, `hist(..., breaks = limites, right = FALSE)` e `boxplot()` (simples e com fórmula `Salario ~ Grau_Instrucao`).
- **Diferença entre Gráfico de Barras e Histograma:**  
  - **Barras (`barplot`):** variáveis qualitativas/categóricas $\rightarrow$ barras **separadas** por espaço (categorias discretas).  
  - **Histograma (`hist`):** variável quantitativa contínua em classes $\rightarrow$ barras **coladas/justapostas** (escala contínua onde o fim de uma classe é o início imediato da outra).

### Questão 5 — Tendência Central, Quantis e Média Agrupada
- **Por que Salário não tem moda nos dados brutos?**  
  Porque `max(table(dados$Salario))` dá `1` — todos os 36 salários são diferentes entre si (série **amodal**).
- **Qual método o R usa em `quantile()`?**  
  Por padrão usa `type = 7` (interpolação linear na posição $h = 1 + (n-1)p$).
- **Por que a média agrupada (`11,22` SM via `weighted.mean`) deu diferente da média original (`11,12` SM)?**  
  Porque na tabela agrupada cada pessoa de uma classe é representada pelo **ponto médio** da classe (`6, 10, 14, 18, 22`), e não pelo seu salário exato.
- **Média vs. Mediana:** Como a distribuição é assimétrica à direita, os salários mais altos puxam a média (`11,12` SM) para cima da mediana (`10,165` SM), fazendo 58,33% dos funcionários ganharem abaixo da média. Logo, a **mediana** representa melhor o salário típico central.

### Questão 6 — Dispersão, CV e *Outliers* ($1,5 \times IQR$)
- **Fórmula do Coeficiente de Variação (Aula 02, Ex. 4c):** $CV = \frac{s}{\bar{x}} \times 100 = \frac{4,5875}{11,1222} \times 100 = 41,25\%$ (alta dispersão relativa, $> 30\%$).
- **Critério de *outliers*:** $IQR = Q_3 - Q_1 = 14,0600 - 7,5525 = 6,5075$.  
  Cercas: $[-2,21;\; 23,82]$ SM. Como o maior salário é `23,30` SM ($< 23,82$), **não há *outliers***, exatamente como mostra o boxplot sem bolinhas isoladas.

### Questão 7 — Escore Padronizado (*Z-score*)
- **Fórmula:** $Z_i = \frac{x_i - \bar{x}}{s}$. Mede quantos desvios-padrão o salário está acima ($Z > 0$) ou abaixo ($Z < 0$) da média.
- **Extremos:** Funcionário 36 tem o maior ($Z = +2,65$) e Funcionário 1 tem o menor ($Z = -1,55$). Sete funcionários têm $Z > 1$ e cinco têm $Z < -1$.

### Questão 8 — Salário por Grau de Instrução e Causalidade
- **Como separamos os grupos?** Com filtro lógico ensinado nas Aulas 01 e 02: `dados$Salario[dados$Grau_Instrucao == "1o Grau"]` (e equivalente para `2o Grau` e `Superior`), aplicando `mean()`, `median()` e `sd()`.
- **Resultados:** Média sobe de `7,84` (1º Grau) $\rightarrow$ `11,53` (2º Grau) $\rightarrow$ `16,48` SM (Superior). O maior desvio-padrão absoluto também está no **Superior** (`4,50` SM).
- **Por que NÃO podemos afirmar causalidade?**  
  Porque é um estudo **observacional e puramente descritivo** (e não um experimento controlado): apesar da clara associação positiva entre instrução e salário, outras variáveis de confusão (cargo, idade, tempo de casa, experiência) também podem explicar as diferenças salariais.
