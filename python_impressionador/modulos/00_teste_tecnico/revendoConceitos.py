"""
1. Listas
"""

#a) Criar e acessar

frutas = ["maça", "banana", "uva"]

#print(frutas[-1])


#b) Adicionar Item

frutas.append("laranja")

#print(frutas)

#c) Tamanho da lista

#print(len(frutas))

#d) Interar com indice - Enumerate

#for i, fruta in enumerate(frutas):
    #print(i,"-",fruta)

#e) Verificar se existe "banana" in frutas

#if "banana" in frutas:
    #print("sim")
    
"""
2. Dicionarios
"""

#a) Criar e acessar

aluno = {"nome": "Lucas", "nota": 8.5}

#print(aluno["nome"])

aluno["curso"] = "Computação"
aluno["nome"] = "João"

#print(aluno)

#b) Acessar sem quebrar o código

#print(aluno.get("nome", 0))

#c) Iterar por Chave e Valor

#for chave, valor in aluno.items():
    #print(chave, valor)
    
"""
3. Fatiamento de String

sintaxe padrão -> sequencia[inicio:fim:passo]
"""

nome = "Matheus"

print(nome[::-1])

# --- Métodos de Strings Importantes ---

# .split(",") -> Divide uma string em lista usando a vírgula
# .strip() -> Remove espaços em branco do início e do fim
# .lower() / .upper() -> Converte para minusculo / maiusculo


    
