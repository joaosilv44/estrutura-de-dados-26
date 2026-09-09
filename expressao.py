def verificar_expressao(expressao):
    pilha = []

    for caractere in expressao:
        if caractere in "([{":
            pilha.append(caractere)

        elif caractere in ")]}":
            if not pilha:
                return False

            topo = pilha[-1]

            if (caractere == ')' and topo != '(') or \
                (caractere == ']' and topo != '[') or \
                (caractere == '}' and topo != '{'):
                return False

            pilha.pop()

    return len(pilha) == 0

expressoes = [
    "(a + b)",
    "{[a * (b + c)}",
    "(a + b]"
]

for expressao in expressoes:
    if verificar_expressao(expressao):
        print(expressao, "-> Balanceada")
    else:
        print(expressao, "-> Não balanceada")