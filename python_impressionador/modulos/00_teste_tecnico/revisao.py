# Dado este texto com dados brutos recebidos de uma API/arquivo:
dados_raw = "  pedro,10;maria,15;joao,8  "

# 1. Limpe os espaços das pontas e separe os registros por ";"
# Dica: use .strip() e .split(";")

# 2. Crie um dicionario 'pontuacoes'
# Percorra os registros, separe nome e nota (por ",") e adicione ao dicionario
# Convertendo a nota para inteiro.

# Resultado esperado final: {"pedro": 10, "maria": 15, "joao": 8}

dados_raw = dados_raw.strip()

dados_raw = dados_raw.split(";")

pontuacoes = {}

for item in dados_raw:
    nome, nota = item.split(",")
    pontuacoes[nome] = int(nota)

#print(pontuacoes)
 