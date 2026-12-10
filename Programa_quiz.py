
pontoazul = 0
jogar_novamente = "s"

while jogar_novamente == "s":

    print("==============================")
    print("       QUIZ DE CONHECIMENTOS")
    print("==============================")
    print("1 - Jogar sozinho")
    print("2 - Jogar contra outra pessoa")
    print("3 - Ver regras")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "4":
        print("Obrigado por jogar!")
        break

    elif opcao == "3":
        print("Cada resposta correta vale 1 ponto.")
        print("Respostas erradas não ganham pontos.")
        print("No X1, cada jogador responde a uma pergunta diferente.")
        print("No X1, vence quem tiver mais pontos.")
        print("Existem três níveis de dificuldade.")

    elif opcao == "1" or opcao == "2":

        jogador1 = input("Nome do jogador 1: ")

        if opcao == "2":
            jogador2 = input("Nome do jogador 2: ")
        else:
            jogador2 = "Computador"

        print("\nEscolha uma categoria:")
        print("1 - Conhecimentos gerais")
        print("2 - Futebol")
        print("3 - Filmes")

        categoria = input("Categoria: ")

        while categoria != "1" and categoria != "2" and categoria != "3":
            print("Categoria inválida!")
            print("1 - Conhecimentos gerais")
            print("2 - Futebol")
            print("3 - Filmes")
            categoria = input("Escolha novamente: ")

        print("\nEscolha a dificuldade:")
        print("1 - Fácil")
        print("2 - Médio")
        print("3 - Difícil")

        dificuldade = input("Dificuldade: ")

        while dificuldade != "1" and dificuldade != "2" and dificuldade != "3":
            print("Dificuldade inválida!")
            print("1 - Fácil")
            print("2 - Médio")
            print("3 - Difícil")
            dificuldade = input("Escolha novamente: ")

        pontoazul = 0
        pontos2 = 0

        for i in range(1, 4):

            print("\n========== RODADA", i, "==========")

            if categoria == "1":

                if dificuldade == "1":

                    if i == 1:
                        pergunta1 = "Qual é a capital da Austrália?"
                        opcaoA1 = "A - Sydney"
                        opcaoB1 = "B - Canberra"
                        opcaoC1 = "C - Melbourne"
                        resposta1_correta = "B"

                        pergunta2 = "Qual planeta é conhecido como Planeta Vermelho?"
                        opcaoA2 = "A - Marte"
                        opcaoB2 = "B - Júpiter"
                        opcaoC2 = "C - Vênus"
                        resposta2_correta = "A"

                    elif i == 2:
                        pergunta1 = "Qual é o maior oceano do planeta?"
                        opcaoA1 = "A - Atlântico"
                        opcaoB1 = "B - Índico"
                        opcaoC1 = "C - Pacífico"
                        resposta1_correta = "C"

                        pergunta2 = "Quantos dias tem um ano bissexto?"
                        opcaoA2 = "A - 364"
                        opcaoB2 = "B - 365"
                        opcaoC2 = "C - 366"
                        resposta2_correta = "C"

                    else:
                        pergunta1 = "Quantos ossos tem aproximadamente um adulto?"
                        opcaoA1 = "A - 206"
                        opcaoB1 = "B - 180"
                        opcaoC1 = "C - 250"
                        resposta1_correta = "A"

                        pergunta2 = "Qual é o idioma oficial do Brasil?"
                        opcaoA2 = "A - Espanhol"
                        opcaoB2 = "B - Português"
                        opcaoC2 = "C - Inglês"
                        resposta2_correta = "B"

                elif dificuldade == "2":

                    if i == 1:
                        pergunta1 = "Qual elemento químico tem o símbolo Fe?"
                        opcaoA1 = "A - Ferro"
                        opcaoB1 = "B - Flúor"
                        opcaoC1 = "C - Fósforo"
                        resposta1_correta = "A"

                        pergunta2 = "Qual elemento químico tem o símbolo Au?"
                        opcaoA2 = "A - Prata"
                        opcaoB2 = "B - Ouro"
                        opcaoC2 = "C - Alumínio"
                        resposta2_correta = "B"

                    elif i == 2:
                        pergunta1 = "Em qual continente fica o deserto do Saara?"
                        opcaoA1 = "A - Ásia"
                        opcaoB1 = "B - África"
                        opcaoC1 = "C - Oceania"
                        resposta1_correta = "B"

                        pergunta2 = "Qual é o menor continente do mundo em área?"
                        opcaoA2 = "A - Europa"
                        opcaoB2 = "B - Oceania"
                        opcaoC2 = "C - Antártida"
                        resposta2_correta = "B"

                    else:
                        pergunta1 = "Qual cientista formulou a teoria da relatividade?"
                        opcaoA1 = "A - Isaac Newton"
                        opcaoB1 = "B - Albert Einstein"
                        opcaoC1 = "C - Galileu Galilei"
                        resposta1_correta = "B"

                        pergunta2 = "Quem pintou a Mona Lisa?"
                        opcaoA2 = "A - Leonardo da Vinci"
                        opcaoB2 = "B - Michelangelo"
                        opcaoC2 = "C - Donatello"
                        resposta2_correta = "A"

                else:

                    if i == 1:
                        pergunta1 = "Qual é o número atômico do carbono?"
                        opcaoA1 = "A - 6"
                        opcaoB1 = "B - 12"
                        opcaoC1 = "C - 8"
                        resposta1_correta = "A"

                        pergunta2 = "Qual é o número atômico do oxigênio?"
                        opcaoA2 = "A - 6"
                        opcaoB2 = "B - 8"
                        opcaoC2 = "C - 16"
                        resposta2_correta = "B"

                    elif i == 2:
                        pergunta1 = "Qual filósofo foi professor de Alexandre, o Grande?"
                        opcaoA1 = "A - Sócrates"
                        opcaoB1 = "B - Platão"
                        opcaoC1 = "C - Aristóteles"
                        resposta1_correta = "C"

                        pergunta2 = "Qual filósofo escreveu A República?"
                        opcaoA2 = "A - Platão"
                        opcaoB2 = "B - Aristóteles"
                        opcaoC2 = "C - Tales"
                        resposta2_correta = "A"

                    else:
                        pergunta1 = "Qual tratado encerrou oficialmente a Primeira Guerra Mundial com a Alemanha?"
                        opcaoA1 = "A - Tratado de Versalhes"
                        opcaoB1 = "B - Tratado de Tordesilhas"
                        opcaoC1 = "C - Tratado de Paris"
                        resposta1_correta = "A"

                        pergunta2 = "Em que ano começou a Segunda Guerra Mundial?"
                        opcaoA2 = "A - 1935"
                        opcaoB2 = "B - 1939"
                        opcaoC2 = "C - 1945"
                        resposta2_correta = "B"

            elif categoria == "2":

                if dificuldade == "1":

                    if i == 1:
                        pergunta1 = "Em que país aconteceu a Copa do Mundo de 2014?"
                        opcaoA1 = "A - Alemanha"
                        opcaoB1 = "B - Brasil"
                        opcaoC1 = "C - Rússia"
                        resposta1_correta = "B"

                        pergunta2 = "Em que país aconteceu a Copa do Mundo de 2018?"
                        opcaoA2 = "A - Rússia"
                        opcaoB2 = "B - Catar"
                        opcaoC2 = "C - África do Sul"
                        resposta2_correta = "A"

                    elif i == 2:
                        pergunta1 = "Qual seleção venceu a Copa do Mundo de 2018?"
                        opcaoA1 = "A - França"
                        opcaoB1 = "B - Croácia"
                        opcaoC1 = "C - Alemanha"
                        resposta1_correta = "A"

                        pergunta2 = "Qual seleção venceu a Copa do Mundo de 2022?"
                        opcaoA2 = "A - Brasil"
                        opcaoB2 = "B - França"
                        opcaoC2 = "C - Argentina"
                        resposta2_correta = "C"

                    else:
                        pergunta1 = "Qual é o nome do principal torneio de clubes da América do Sul?"
                        opcaoA1 = "A - Champions League"
                        opcaoB1 = "B - Libertadores"
                        opcaoC1 = "C - Europa League"
                        resposta1_correta = "B"

                        pergunta2 = "Quantos jogadores cada time tem em campo normalmente?"
                        opcaoA2 = "A - 10"
                        opcaoB2 = "B - 11"
                        opcaoC2 = "C - 12"
                        resposta2_correta = "B"

                elif dificuldade == "2":

                    if i == 1:
                        pergunta1 = "Qual país venceu a primeira Copa do Mundo, em 1930?"
                        opcaoA1 = "A - Argentina"
                        opcaoB1 = "B - Brasil"
                        opcaoC1 = "C - Uruguai"
                        resposta1_correta = "C"

                        pergunta2 = "Qual seleção tem mais títulos de Copa do Mundo?"
                        opcaoA2 = "A - Alemanha"
                        opcaoB2 = "B - Itália"
                        opcaoC2 = "C - Brasil"
                        resposta2_correta = "C"

                    elif i == 2:
                        pergunta1 = "Qual clube brasileiro é conhecido como Tricolor Paulista?"
                        opcaoA1 = "A - São Paulo"
                        opcaoB1 = "B - Santos"
                        opcaoC1 = "C - Palmeiras"
                        resposta1_correta = "A"

                        pergunta2 = "Qual clube brasileiro é conhecido como Peixe?"
                        opcaoA2 = "A - Corinthians"
                        opcaoB2 = "B - Santos"
                        opcaoC2 = "C - Botafogo"
                        resposta2_correta = "B"

                    else:
                        pergunta1 = "Qual jogador ficou conhecido como Fenômeno?"
                        opcaoA1 = "A - Ronaldinho Gaúcho"
                        opcaoB1 = "B - Ronaldo Nazário"
                        opcaoC1 = "C - Rivaldo"
                        resposta1_correta = "B"

                        pergunta2 = "Qual jogador brasileiro é conhecido como Rei do Futebol?"
                        opcaoA2 = "A - Pelé"
                        opcaoB2 = "B - Zico"
                        opcaoC2 = "C - Romário"
                        resposta2_correta = "A"

                else:

                    if i == 1:
                        pergunta1 = "Qual seleção eliminou o Brasil na Copa de 2006?"
                        opcaoA1 = "A - Itália"
                        opcaoB1 = "B - França"
                        opcaoC1 = "C - Alemanha"
                        resposta1_correta = "B"

                        pergunta2 = "Qual seleção eliminou o Brasil na Copa de 2010?"
                        opcaoA2 = "A - Espanha"
                        opcaoB2 = "B - Holanda"
                        opcaoC2 = "C - Uruguai"
                        resposta2_correta = "B"

                    elif i == 2:
                        pergunta1 = "Qual clube venceu a primeira edição da Champions League com esse nome, na temporada 1992-93?"
                        opcaoA1 = "A - Milan"
                        opcaoB1 = "B - Barcelona"
                        opcaoC1 = "C - Olympique de Marseille"
                        resposta1_correta = "C"

                        pergunta2 = "Qual clube tem mais títulos da Champions League?"
                        opcaoA2 = "A - Real Madrid"
                        opcaoB2 = "B - Milan"
                        opcaoC2 = "C - Liverpool"
                        resposta2_correta = "A"

                    else:
                        pergunta1 = "Qual país sediou a Copa do Mundo de 1994?"
                        opcaoA1 = "A - Estados Unidos"
                        opcaoB1 = "B - México"
                        opcaoC1 = "C - Itália"
                        resposta1_correta = "A"

                        pergunta2 = "Em que ano o Brasil conquistou o penta?"
                        opcaoA2 = "A - 1998"
                        opcaoB2 = "B - 2002"
                        opcaoC2 = "C - 2006"
                        resposta2_correta = "B"

            else:

                if dificuldade == "1":

                    if i == 1:
                        pergunta1 = "Qual ator interpreta o Homem de Ferro nos filmes da Marvel?"
                        opcaoA1 = "A - Chris Evans"
                        opcaoB1 = "B - Robert Downey Jr."
                        opcaoC1 = "C - Chris Hemsworth"
                        resposta1_correta = "B"

                        pergunta2 = "Qual herói usa um escudo com uma estrela?"
                        opcaoA2 = "A - Capitão América"
                        opcaoB2 = "B - Thor"
                        opcaoC2 = "C - Hulk"
                        resposta2_correta = "A"

                    elif i == 2:
                        pergunta1 = "Qual é o nome do reino de Elsa em Frozen?"
                        opcaoA1 = "A - Arendelle"
                        opcaoB1 = "B - Nárnia"
                        opcaoC1 = "C - Atlântida"
                        resposta1_correta = "A"

                        pergunta2 = "Qual é o nome do boneco de neve amigo de Elsa e Anna?"
                        opcaoA2 = "A - Sven"
                        opcaoB2 = "B - Kristoff"
                        opcaoC2 = "C - Olaf"
                        resposta2_correta = "C"

                    else:
                        pergunta1 = "Qual é o nome do leão protagonista de O Rei Leão?"
                        opcaoA1 = "A - Scar"
                        opcaoB1 = "B - Timão"
                        opcaoC1 = "C - Simba"
                        resposta1_correta = "C"

                        pergunta2 = "Qual é o nome do caubói protagonista de Toy Story?"
                        opcaoA2 = "A - Buzz"
                        opcaoB2 = "B - Woody"
                        opcaoC2 = "C - Rex"
                        resposta2_correta = "B"

                elif dificuldade == "2":

                    if i == 1:
                        pergunta1 = "Quem dirigiu o filme Titanic, lançado em 1997?"
                        opcaoA1 = "A - Steven Spielberg"
                        opcaoB1 = "B - James Cameron"
                        opcaoC1 = "C - Christopher Nolan"
                        resposta1_correta = "B"

                        pergunta2 = "Quem dirigiu o filme Jurassic Park, de 1993?"
                        opcaoA2 = "A - Steven Spielberg"
                        opcaoB2 = "B - George Lucas"
                        opcaoC2 = "C - Ridley Scott"
                        resposta2_correta = "A"

                    elif i == 2:
                        pergunta1 = "Qual é o nome do planeta onde vive o Superman?"
                        opcaoA1 = "A - Krypton"
                        opcaoB1 = "B - Asgard"
                        opcaoC1 = "C - Tatooine"
                        resposta1_correta = "A"

                        pergunta2 = "Qual é o nome do planeta onde vive Luke Skywalker no início de Star Wars?"
                        opcaoA2 = "A - Hoth"
                        opcaoB2 = "B - Tatooine"
                        opcaoC2 = "C - Naboo"
                        resposta2_correta = "B"

                    else:
                        pergunta1 = "Qual ator interpretou o Coringa no filme de 2019?"
                        opcaoA1 = "A - Joaquin Phoenix"
                        opcaoB1 = "B - Heath Ledger"
                        opcaoC1 = "C - Jared Leto"
                        resposta1_correta = "A"

                        pergunta2 = "Qual ator interpretou o Coringa em Batman: O Cavaleiro das Trevas (2008)?"
                        opcaoA2 = "A - Jack Nicholson"
                        opcaoB2 = "B - Heath Ledger"
                        opcaoC2 = "C - Joaquin Phoenix"
                        resposta2_correta = "B"

                else:

                    if i == 1:
                        pergunta1 = "Qual diretor fez o filme Pulp Fiction?"
                        opcaoA1 = "A - Martin Scorsese"
                        opcaoB1 = "B - Quentin Tarantino"
                        opcaoC1 = "C - Francis Ford Coppola"
                        resposta1_correta = "B"

                        pergunta2 = "Qual diretor fez o filme O Poderoso Chefão (1972)?"
                        opcaoA2 = "A - Francis Ford Coppola"
                        opcaoB2 = "B - Stanley Kubrick"
                        opcaoC2 = "C - Alfred Hitchcock"
                        resposta2_correta = "A"

                    elif i == 2:
                        pergunta1 = "Qual filme venceu o Oscar de Melhor Filme em 2020?"
                        opcaoA1 = "A - 1917"
                        opcaoB1 = "B - Coringa"
                        opcaoC1 = "C - Parasita"
                        resposta1_correta = "C"

                        pergunta2 = "De qual país é o filme Parasita?"
                        opcaoA2 = "A - Japão"
                        opcaoB2 = "B - Coreia do Sul"
                        opcaoC2 = "C - China"
                        resposta2_correta = "B"

                    else:
                        pergunta1 = "Qual ator interpretou o personagem Hannibal Lecter em O Silêncio dos Inocentes?"
                        opcaoA1 = "A - Anthony Hopkins"
                        opcaoB1 = "B - Al Pacino"
                        opcaoC1 = "C - Jack Nicholson"
                        resposta1_correta = "A"

                        pergunta2 = "Qual atriz interpretou Clarice Starling em O Silêncio dos Inocentes?"
                        opcaoA2 = "A - Meryl Streep"
                        opcaoB2 = "B - Jodie Foster"
                        opcaoC2 = "C - Nicole Kidman"
                        resposta2_correta = "B"

            print("\nVez de", jogador1)

            resposta1 = ""

            while resposta1 != "A" and resposta1 != "B" and resposta1 != "C":
                print("\n" + pergunta1)
                print(opcaoA1)
                print(opcaoB1)
                print(opcaoC1)
                resposta1 = input("Sua resposta: ").upper()

                if resposta1 != "A" and resposta1 != "B" and resposta1 != "C":
                    print("Resposta inválida! Escolha A, B ou C.")

            if resposta1 == resposta1_correta:
                print("Resposta correta! +1 ponto")
                pontoazul = pontoazul + 1
            else:
                print("Resposta errada! Você não ganhou pontos.")

            print("\n" * 40)

            if opcao == "2":

                print("Agora é a vez de", jogador2)

                resposta2 = ""

                while resposta2 != "A" and resposta2 != "B" and resposta2 != "C":
                    print("\n" + pergunta2)
                    print(opcaoA2)
                    print(opcaoB2)
                    print(opcaoC2)
                    resposta2 = input("Sua resposta: ").upper()

                    if resposta2 != "A" and resposta2 != "B" and resposta2 != "C":
                        print("Resposta inválida! Escolha A, B ou C.")

                if resposta2 == resposta2_correta:
                    print("Resposta correta! +1 ponto")
                    pontos2 = pontos2 + 1
                else:
                    print("Resposta errada! Você não ganhou pontos.")

                print("\n" * 40)

            print("\n========== PLACAR ==========")
            print(jogador1, ":", pontoazul)

            if opcao == "2":
                print(jogador2, ":", pontos2)

        print("\n========== RESULTADO FINAL ==========")
        print(jogador1, ":", pontoazul, "pontos")

        if opcao == "2":
            print(jogador2, ":", pontos2, "pontos")

            if pontoazul > pontos2:
                print("VENCEDOR:", jogador1)

            elif pontos2 > pontoazul:
                print("VENCEDOR:", jogador2)

            else:
                print("EMPATE!")

        else:
            print("Fim do jogo!")

    else:
        print("Opção inválida!")

    jogar_novamente = input("\nDeseja voltar ao menu? (s/n): ").lower()

print("Programa encerrado!")