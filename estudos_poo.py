# ------------------------------------------------------------------------------------------

# Sem o uso do dataclass:

# class Fruta:
#     def __init__(self, nome):
#         self.nome = nome

# lista_frutas = []

# while True:
#     fruta_nome = input("Digite o nome da fruta ou 'sair' para terminar: ").lower()
#     if fruta_nome.lower() == "sair":
#         break

#     nova_fruta = Fruta(fruta_nome)
#     lista_frutas.append(nova_fruta)

# print("\nFrutas adicionadas:")

# for fruta in lista_frutas:
#     print(fruta.nome)

# Com uso do dataclass para simplificar a criação da classe Fruta:

from dataclasses import dataclass


@dataclass
class Fruta:
    nome: str

    def __str__(self):
        return self.nome


lista_frutas = []

while True:
    fruta_nome = input("Digite o nome da fruta ou 'sair' para terminar: ").lower()
    if fruta_nome.lower() == "sair":
        break

    nova_fruta = Fruta(fruta_nome)

    lista_frutas.append(nova_fruta)

print("\nFrutas adicionadas:")

for fruta in lista_frutas:
    print(fruta)
