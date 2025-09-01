# exercicios_dicionarios.py

# 1. Função que conta as palavras em uma lista
def contar_palavras(lista):
    d = {}
    for palavra in lista:
        d[palavra] = d.get(palavra, 0) + 1
    return d


# 2. Invertendo um dicionário
def inverter_dicionario(d):
    return {valor: chave for chave, valor in d.items()}


# 3. Dicionário com listas e médias
def calcular_medias(alunos):
    medias = {}
    for nome, notas in alunos.items():
        medias[nome] = sum(notas) / len(notas)
    return medias


# 4. Mesclando dois dicionários
def mesclar_dicts(d1, d2):
    novo = d1.copy()
    novo.update(d2)
    return novo


# 5. Ordenando dicionário por valor
def ordenar_por_valor(d):
    return dict(sorted(d.items(), key=lambda x: x[1], reverse=True))


# ==========================
# TESTES (executa tudo aqui)
# ==========================

if __name__ == "__main__":
    # 1. Contagem de palavras
    palavras = ["maçã", "banana", "maçã", "laranja", "banana", "maçã"]
    print("1. Contagem de palavras:")
    print(contar_palavras(palavras))
    print()

    # 2. Inverter dicionário
    d = {"a": 1, "b": 2, "c": 3}
    print("2. Inverter dicionário:")
    print(inverter_dicionario(d))
    print()

    # 3. Médias de alunos
    alunos = {
        "Ana": [7, 8, 9],
        "Carlos": [5, 6, 7],
        "Beatriz": [10, 9, 8]
    }
    print("3. Médias dos alunos:")
    medias = calcular_medias(alunos)
    for nome, media in medias.items():
        print(f"{nome}: média = {media:.2f}")
    print()

    # 4. Mesclar dicionários
    d1 = {"a": 1, "b": 2}
    d2 = {"b": 3, "c": 4}
    print("4. Mesclar dicionários:")
    print(mesclar_dicts(d1, d2))
    print()

    # 5. Ordenar por valor
    pontuacoes = {"João": 50, "Maria": 80, "Pedro": 70}
    print("5. Ordenar por valor:")
    ordenado = ordenar_por_valor(pontuacoes)
    for nome, pontos in ordenado.items():
        print(f"{nome}: {pontos}")
