## Código para análise dos Crimes Violentos Letais Intencionais (CVLI) em Fortaleza 2024 e 2025

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("/content/base.xlsx")

## Fazer uma tabela com as frequências simples e relativas para as variáveis: Natureza, Meio Empregado, Gênero, Escolaridade da Vítima, Raça da Vítima e Dia da Semana.

variaveis = [
    "Natureza",
    "Meio Empregado",
    "Gênero",
    "Escolaridade da Vítima",
    "Raça da Vítima",
    "Dia da Semana"
]

for var in variaveis:
    freq = pd.DataFrame({
        "Freq. simples": df[var].value_counts(),
        "Freq. relativa (%)": (df[var].value_counts(normalize=True) * 100).round(1)
    })

    print(f"\nFrequências para: {var}")
    print(freq)

## Corrigido!
## Montar tabela cruzada com as frequências simples e relativas para as variáveis: Meio Empregado versus Gênero e Escolaridade da Vítima versus Raça da Vítima.

## Tabela cruzada Meio Empregado x Gênero (freq. simples)

print("Tabela cruzada Meio Empregado x Gênero (freq. simples)")

tabela_meio_genero = pd.crosstab(
    df["Meio Empregado"],
    df["Gênero"]
)

print(tabela_meio_genero)

## Tabela cruzada Meio Empregado x Gênero (freq. relativa %)

print("\nTabela cruzada Meio Empregado x Gênero (freq. relativa %)")

tabela_meio_genero_rel = pd.crosstab(
    df["Meio Empregado"],
    df["Gênero"],
    normalize="index"
) * 100

tabela_meio_genero_rel = tabela_meio_genero_rel.round(1)

print(tabela_meio_genero_rel)

## Tabela cruzada Escolaridade da Vítima x Raça da Vítima (freq. simples)

print("Tabela cruzada Escolaridade da Vítima x Raça da Vítima (freq. simples)")

tabela_escolaridade_raca = pd.crosstab(
    df["Escolaridade da Vítima"],
    df["Raça da Vítima"]
)

print(tabela_escolaridade_raca)

## Tabela cruzada Escolaridade da Vítima x Raça da Vítima (freq. relativa %)

print("\nTabela cruzada Escolaridade da Vítima x Raça da Vítima (freq. relativa %)")

tabela_escolaridade_raca_rel = pd.crosstab(
    df["Escolaridade da Vítima"],
    df["Raça da Vítima"],
    normalize="index"
) * 100

tabela_escolaridade_raca_rel = tabela_escolaridade_raca_rel.round(1)

print(tabela_escolaridade_raca_rel)

## Montar gráfico de setor para as variáveis: Gênero e Meio Empregado.

print("\n")
print("Gráfico de setor para Gênero")
freq_genero = df["Gênero"].value_counts()

freq_genero.plot.pie(autopct='%1.1f%%')

plt.ylabel("")
plt.title("Distribuição por Gênero")
plt.show()

print("\n")
print("Gráfico de setor para Meio Empregado")
freq_meio_empregado = df["Meio Empregado"].value_counts()

freq_meio_empregado.plot.pie(autopct='%1.1f%%')

plt.ylabel("")
plt.title("Distribuição por Meio Empregado")
plt.show()

## Montar gráfico de barra para as variáveis: Dia da Semana e Escolaridade da Vítima.

print("\n")
print("Gráfico de barra para a variável Dia da Semana")
freq_dia = df["Dia da Semana"].value_counts()

freq_dia.plot.bar()

plt.title("Distribuição por Dia da Semana")
plt.xlabel("Dia da Semana")
plt.ylabel("Frequência")
plt.xticks(rotation=45)

plt.show()

print("\n")
print("Gráfico de barra para a variável Escolaridade da Vítima")
freq_escolaridade_vitima = df["Escolaridade da Vítima"].value_counts()

freq_escolaridade_vitima.plot.bar()

plt.title("Distribuição por Escolaridade da Vítima")
plt.xlabel("Escolaridade da Vítima")
plt.ylabel("Frequência")
plt.xticks(rotation=45)

plt.show()

## Montar gráfico por linha para as variáveis: Data em mês, Data em ano e Hora

## Converte datas de dia/mês/ano para ano/mês/dia
datas = pd.to_datetime(df["Data"], dayfirst=True)

## Foca no mês de cada linha
meses = df["Data"].dt.month

## Calcula o número de ocorrências de cada mês
freq_mes = meses.value_counts().sort_index()

## Prepara o gráfico
freq_mes.plot.line(marker="o")

## Configura o gráfico
plt.xlabel("Mês")
plt.ylabel("Número de ocorrências")
plt.title("Ocorrências por mês")
plt.show()

## Foca no ano de cada linha
anos = df["Data"].dt.year

## Calcula o número de ocorrências de cada ano
freq_ano = anos.value_counts().sort_index()

## Prepara o gráfico
freq_ano.plot.line(marker="o")

## Configura o gráfico
plt.xlabel("Ano")
plt.ylabel("Número de ocorrências")
plt.title("Ocorrências por ano")
plt.show()

# Formata as horas
horas = pd.to_datetime(df["Hora"], format="%H:%M:%S")

# Foca na hora de cada linha
hora_dia = horas.dt.hour

# Calcula o número de ocorrências de cada hora
freq_hora = hora_dia.value_counts().sort_index()

## Prepara o gráfico
freq_hora.plot.line(marker="o")

## Configura o gráfico
plt.xlabel("Hora")
plt.ylabel("Número de ocorrências")
plt.title("Ocorrências por hora")
plt.show()

## Determinar as medidas de posição , dispersão e separatrizes para as variáveis: Idade da Vítima

## Converte os dados de string para número
## "coerce" garanta que dados como "Não Informada" sejam tratados como NaN
idades = pd.to_numeric(df["Idade da Vítima"], errors="coerce")

## Retorna todas as métricas básicas
## print(idades.describe())

media = idades.mean()
mediana = idades.median()
moda = idades.mode()[0]

print("Média:", media)
print("Mediana:", mediana)
print("Moda:", moda)

variancia = idades.var()
desvio_padrao = idades.std()
amplitude = idades.max() - idades.min()

print("Variância:", variancia)
print("Desvio padrão:", desvio_padrao)
print("Amplitude:", amplitude)

quartis = idades.quantile([0.25, 0.50, 0.75])
print(quartis)

## Determinar o boxplot para as variáveis: Idade da Vítima

idades.plot.box()

plt.title("Boxplot da Idade da Vítima")
plt.ylabel("Idade")
plt.show()

