import random


def criar_tabuleiro(linhas, colunas):
    tab = []
    for i in range(linhas):
        linha = []
        for j in range(colunas):
            linha.append("~")
        tab.append(linha)
    return tab


def mostrar_tabuleiro(tab):
    for linha in tab:
        print(" ".join(linha))
    print()


def posicionar_navios_jogador(tab, qtd):
    print("Posicione seus", qtd, "navios!")
    for k in range(qtd):
        print("Navio", k+1)
        linha = int(input("Linha (1 a 5): "))
        coluna = int(input("Coluna (1 a 10): "))
        while tab[linha][coluna] == "N":
            print("Já tem navio aqui! Escolha outra posição.")
            linha = int(input("Linha (1 a 5): "))
            coluna = int(input("Coluna (1 a 10): "))
        linha -= 1
        coluna -=1

        tab[linha][coluna] = "N"


def posicionar_navios_computador(tab, qtd):
    for i in range(qtd):
        linha = random.randint(0,4)
        coluna = random.randint(0,9)
        while tab[linha][coluna] == "N":
            linha = random.randint(0,4)
            coluna = random.randint(0,9)
        tab[linha][coluna] = "N"


def ataque_jogador(tab_real, tab_visivel, navios):
    print("Sua vez de atacar!")
    linha = int(input("Linha alvo (1 a 5): "))
    coluna = int(input("Coluna alvo (1 a 10): "))
    linha -=1
    coluna -=1

    if tab_real[linha][coluna] == "N":
        print("ACERTOU! Você afundou um navio!")
        tab_visivel[linha][coluna] = "X"
        tab_real[linha][coluna] = "-"
        navios -= 1
    else:
        print("ÁGUA! Nenhum navio atingido.")
        tab_visivel[linha][coluna] = "O"

    return navios


def ataque_computador(tab_real, tab_visivel, navios):
    print("\nVez do computador atacar...")
    linha = random.randint(0,4)
    coluna = random.randint(0,9)

    print("Computador atacou:", linha, coluna)

    if tab_real[linha][coluna] == "N":
        print("Computador ACERTOU seu navio!")
        tab_visivel[linha][coluna] = "X"
        tab_real[linha][coluna] = "-"
        navios -= 1
    else:
        print("Computador errou.")
        tab_visivel[linha][coluna] = "O"

    return navios


def jogo():
    linhas = 5
    colunas = 10
    qtd_navios = 5

    
    tab_jogador = criar_tabuleiro(linhas, colunas)
    tab_computador = criar_tabuleiro(linhas, colunas)

   
    tab_jogador_visivel = criar_tabuleiro(linhas, colunas)
    tab_computador_visivel = criar_tabuleiro(linhas, colunas)

   
    posicionar_navios_jogador(tab_jogador, qtd_navios)
    posicionar_navios_computador(tab_computador, qtd_navios)

    
    navios_jogador = qtd_navios
    navios_computador = qtd_navios

    print("\nJogo iniciado!")
    print("Seu tabuleiro:")
    mostrar_tabuleiro(tab_jogador_visivel)

    print("Tabuleiro do computador:")
    mostrar_tabuleiro(tab_computador_visivel)

    
    while True:

        
        navios_computador = ataque_jogador(tab_computador, tab_computador_visivel, navios_computador)
        mostrar_tabuleiro(tab_computador_visivel)
        print("Navios restantes do computador:", navios_computador)

        if navios_computador == 0:
            print("\nVOCÊ VENCEU!! Parabéns!")
            print("Obrigado por jogar")
            break

        
        navios_jogador = ataque_computador(tab_jogador, tab_jogador_visivel, navios_jogador)
        mostrar_tabuleiro(tab_jogador_visivel)
        print("Seus navios restantes:", navios_jogador)

        if navios_jogador == 0:
            print("\nO computador venceu! Fim de jogo.")
            break
    print ("\njogo desenvolvido por Lorenzo Crosato")


jogo()
