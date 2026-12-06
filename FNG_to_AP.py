
def fng_to_ap(gramatica, varInicial):
    transicoes = []
    cabecas = []
    terminais = []

    transicoes.append({
        "origem": "q0",
        "fita": "ε",
        "Rpilha": "ε",
        "Wpilha": [varInicial],
        "destino": "q1"
    })

    for cabeca, producoes in gramatica.items():
        cabecas.append(cabeca)
        for producao in producoes:
            terminal = producao[0]
            if terminal not in terminais:
                terminais.append(terminal)

            alpha = producao[1:]

            transicoes.append({
                "origem": "q1",
                "fita": terminal,
                "Rpilha": cabeca,
                "Wpilha": alpha,
                "destino": "q1"
            })

    transicoes.append({
        "origem": "q1",
        "fita": "?",
        "Rpilha": "?",
        "Wpilha": [],
        "destino": "qf"
    })

    return cabecas, terminais, transicoes


def exibir_transicoes(transicoes):
    saida = "δ:\n"
    for transicao in transicoes:
        origem, fita, Rpilha, Wpilha, destino = transicao.values()
        gravacao = "".join(Wpilha) if Wpilha else "ε"

        saida += f"δ({origem}, {fita}, {Rpilha}) = {{({destino}, {gravacao})}}\n"

    return saida


def exibir_AP(fng):
    cabecas, terminais, transicoes = fng

    alfabeto = ", ".join(terminais)
    variaveis = ", ".join(cabecas)
    formal = f"M = ({{{alfabeto}}}, {{q0, q1, qf}}, δ, q0, {{qf}}, {{{variaveis}}})\n"
    producoes = exibir_transicoes(transicoes)
    print(formal + producoes)


def separar_simbolos(producao):
    simbolos = []
    i = 0

    while i < len(producao):
        simbolo = producao[i]

        if simbolo.isupper():
            i += 1
            while i < len(producao) and producao[i].isdigit():
                simbolo += producao[i]
                i += 1

            simbolos.append(simbolo)

        else:
            simbolos.append(simbolo)
            i += 1

    return simbolos

def main():

    print("CONVERSOR FNG -> AP\n")
    print("\nInsira as regras de producao da gramatica.")
    print("Exemplo: S -> aC | bC")
    print("ENTER em branco: finalizar gramatica.")
    print("0: encerrar o programa.\n")

    while True:
        gramatica = {}
        while True:
            linha = input().strip()

            if linha == "0":
                print("\nPrograma encerrado.")
                return

            if not linha:
                break

            cabeca, producoes = linha.split("->", 1)
            cabeca = cabeca.strip()
            regras = producoes.split("|")

            gramatica[cabeca] = [
                separar_simbolos(producao.strip())
                for producao in regras
            ]

        if not gramatica:
            print("Nenhuma regra detectada. Tente novamente.")
            continue

        varInicial = next(iter(gramatica))

        ap = fng_to_ap(gramatica, varInicial)

        print("\nAutomato de pilha correspondente:\n")
        exibir_AP(ap)


if __name__ == "__main__":
    main()
