import math
import tkinter as tk
from tkinter import messagebox
"""
janela = tk.Tk()
janela.title("Lista De Jogos")
janela.geometry("1280x920")
def captar():
    opcao = int()
# Adicione outros elementos aqui (botões, rótulos, etc.)

rotulo = tk.Label(janela,text = "===== Jogos =====",font=("Arial", 30), fg="black").pack()
rotulo1 = tk.Label(janela,text = "1 - Adicionar Jogo",font=("Arial", 20), fg="black").pack()
rotulo2 = tk.Label(janela,text = "2 - Listar Jogos",font=("Arial", 20), fg="black").pack()
rotulo3 = tk.Label(janela,text = "3 - Remover Jogo",font=("Arial", 20), fg="black").pack()
rotulo4 = tk.Label(janela,text = "4 - Pesquisar jogo",font=("Arial", 20), fg="black").pack()
rotulo5 = tk.Label(janela,text = "4 - Pesquisar jogo",font=("Arial", 20), fg="black").pack()
rotulo6 = tk.Label(janela,text = "5 - Sair",font=("Arial", 20), fg="black").pack()

janela.mainloop()"""

Jogos = [["The last of us" ,"Neil Druckmann" ,"2013" , "R$224"], ["Minecraft", "Notch", "2011", "R$10"], ["Roblox", "David Baszucki", "2006", "Grátis"], ["Grand Theft Auto V", "Rockstar North", "2013", "R$100"]]
# 1- Nome do jogo, 2- Criador, 3- Ano que lançou, 4- Preço

def adicionar_jogo():
    print("")
    nome = input("Escreva o nome do Jogo: ")
    print("Ótima escolha!")
    criador = input("Escreva o nome do Criador/Empresa: ")
    ano = input("Diga-nos o ano de lançamento: ")
    preco = input("Qual é o preço desse jogo em reais: ")
    preco  = "R$" + preco
    jogo = [nome, criador, ano, preco]
    Jogos.append(jogo)
    print("Jogo adicionado com sucesso\n")
def remover(n):
    case = ""
    try:
        a = int(n)
        case = "int"
    except:
        case = "str"
    if case == "int":
        if a < 1 or a > len(Jogos) or a%1 != 0:
            print("Entrada inválida")
            return
        print(f"Você removeu o jogo: {Jogos[a - 1][0]}")
        Jogos.remove(Jogos[a - 1])
    else:
        encontrado = False
        ind = 0
        for jogo in Jogos:
            if n == jogo[0]:
                encontrado = True
                print(f"Você removeu o jogo: {jogo[0]}")
                Jogos.remove(jogo)
                return
        print("Jogo não encontrado")
def exibir(n):
    print("")
    caso = ""
    try:
        b = int(n)
        caso = "int"
    except:
        caso = "str"
    if caso == "int":
        if b == -1:
            for jogo in Jogos:
                print(f"{Jogos.index(jogo) + 1}º jogo: ")
                print(f"Nome: {jogo[0]}")
                print(f"Criador: {jogo[1]}")
                print(f"Ano de lançamento: {jogo[2]}")
                print(f"Preço: {jogo[3]}\n")
            return
        else:
            if b < 1:
                b = 1
            b = min(math.floor(b), len(Jogos))
            print(f"Posição: {b}")
            print(f"Nome: {Jogos[b - 1][0]}")
            print(f"Criador: {Jogos[b - 1][1]}")
            print(f"Ano de lançamento: {Jogos[b - 1][2]}")
            print(f"Preço: {Jogos[b - 1][3]}")
            return
    else:
        for jogo in Jogos:
            if jogo[0] == n:
                print("Jogo encontrado!")
                print(f"Posição: {Jogos.index(jogo) + 1}")
                print(f"Nome: {jogo[0]}")
                print(f"Criador: {jogo[1]}")
                print(f"Ano de lançamento: {jogo[2]}")
                print(f"Preço: {jogo[3]}")
                return
        print("Nenhum jogo com esse nome encontrado")
while True:
    print("===== Jogos =====")
    print("Digite: ")
    print("1 - Adicionar Jogo")
    print("2 - Listar Jogos")
    print("3 - Remover Jogo")
    print("4 - Pesquisar jogo")
    print("5 - Sair")
    try:
        opcao = int(input("Escolha uma opção: "))
    except:
        print("Entrada inválida\n")
        continue
    if opcao == 1:
        adicionar_jogo()
    elif opcao == 2:
        exibir(-1)
    elif opcao == 3:
        J = input("Qual a posição ou nome do jogo que você quer remover: ")
        remover(J)
        print("")
    elif opcao == 4:
        K = input("Qual posição ou nome do jogo buscado: ")
        exibir(K)
        print("")
    elif opcao == 5:
        break
    else:
        print("Entrada inválida\n")