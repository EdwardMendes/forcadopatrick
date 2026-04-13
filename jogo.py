import random
import os

def criar_arquivos_temas():
    """Cria os arquivos de texto com 50 palavras cada, se não existirem."""
    temas = {
        "animais.txt": "leao tigre elefante girafa zebra macaco hipopotamo jacare baleia golfinho arara tucano papagaio cobra lagarto tartaruga sapo perereca coelho esquilo rato morcego urso lobo raposa hiena cavalo vaca porco ovelha cabra galinha pato peru ganso cisne aguia falcao coruja pinguim foca morsa tubarao polvo lula caranguejo lagosta camarao abelha formiga aranha",
        "frutas.txt": "banana maca pera uva melancia morango abacaxi manga laranja limao mexerica amora cereja framboesa mirtilo caju goiaba jabuticaba pitanga carambola jaca nêspera figo tamara damasco ameixa caqui coco maracuja kiwi roma abacate tacho jambo cupuacu graviola siriguela fruta-pao groselha lichia tucuma murici acerola pitaya nêspera",
        "objetos.txt": "cadeira mesa armario cama sofa estante prateleira escrivaninha banco poltrona abajur lampada espelho quadro tapete cortina relogio telefone celular notebook computador teclado mouse monitor impressora fone camera controle garrafa copo prato talher panela frigideira balde vassoura rodo pa lixeira tesoura caneta lapis borracha regua caderno livro mochila"
    }
    for nome_arq, conteudo in temas.items():
        if not os.path.exists(nome_arq):
            with open(nome_arq, "w", encoding="utf-8") as f:
                f.write(conteudo)

def jogar_forca():
    print("\n=== JOGO DA FORCA ===")
    criar_arquivos_temas()
    
    print("Escolha o tema:\n1 - Animais\n2 - Frutas\n3 - Objetos")
    opcao = input("Opção: ")
    
    arquivos = {"1": "animais.txt", "2": "frutas.txt", "3": "objetos.txt"}
    
    if opcao not in arquivos:
        print("Opção inválida!")
        return

    # Sorteio da palavra
    with open(arquivos[opcao], "r", encoding="utf-8") as f:
        palavras = f.read().split()
    
    palavra_secreta = random.choice(palavras).upper()
    letras_acertadas = ["_" for _ in palavra_secreta]
    erros = 0
    max_erros = 6
    letras_tentadas = []

    while erros < max_erros and "_" in letras_acertadas:
        print(f"\nPalavra: {' '.join(letras_acertadas)}")
        print(f"Erros: {erros}/{max_erros} | Tentativas: {', '.join(letras_tentadas)}")
        
        chute = input("Digite uma letra: ").strip().upper()

        if chute in letras_tentadas:
            print("Você já tentou essa letra!")
            continue

        letras_tentadas.append(chute)

        if chute in palavra_secreta:
            for i, letra in enumerate(palavra_secreta):
                if letra == chute:
                    letras_acertadas[i] = chute
            print("Acertou!")
        else:
            erros += 1
            print(f"Errou! A letra {chute} não existe na palavra.")

    if "_" not in letras_acertadas:
        print(f"\nPARABÉNS! Você venceu. A palavra era: {palavra_secreta}")
    else:
        print(f"\nENFORCOU! Você atingiu o limite de erros. A palavra era: {palavra_secreta}")

def jogar_adivinhacao():
    print("\n=== JOGO DE ADIVINHAÇÃO ===")
    numero_secreto = random.randint(1, 100)
    tentativas = 0
    
    while True:
        chute = int(input("Chute um número entre 1 e 100: "))
        tentativas += 1
        
        if chute == numero_secreto:
            print(f"Acertou em {tentativas} tentativas!")
            break
        elif chute < numero_secreto:
            print("O número secreto é MAIOR.")
        else:
            print("O número secreto é MENOR.")


while True:
    print("\n" + "="*20)
    print("  MENU DE JOGOS")
    print("="*20)
    print("1 - Jogar Forca")
    print("2 - Jogar Adivinhação")
    print("0 - Sair")
    
    escolha = input("\nO que deseja fazer? ")

    if escolha == "1":
        jogar_forca()
    elif escolha == "2":
        jogar_adivinhacao()
    elif escolha == "0":
        print("Saindo do programa... Até logo!")
        break
    else:
        print("Opção inválida! Tente novamente.")