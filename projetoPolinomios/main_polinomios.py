import sys
from projetoPolinomio import Polinomio


def analisarLinhaPolinomio(linha):
    """
    Recebe uma linha do tipo '-3 5 6 3 -7 1 8 0' (pares coeficiente-grau) e devolve uma lista de tuplas (coeficiente, grau).
    """
    valores = linha.split()
    pares = []
    for i in range(0, len(valores), 2):
        coeficiente = float(valores[i])
        grau = int(float(valores[i + 1]))
        pares.append((coeficiente, grau))
    return pares

def construirPolinomio(pares):
    """Constrói um Polinomio a partir de uma lista de tuplas."""
    p = Polinomio()
    for coeficiente, grau in pares:
        p.inserir(coeficiente, grau)
    
    return p

def formatarNumero(n):
    """Evitar mostrar float quando o valor inteiro."""
    if float(n) == int(n):
        return str(int(n))
    return str(n)

def processarArquivo(caminho):
    with open(caminho, "r", encoding="utf-8") as f:
        linhas = [l.strip() for l in f if l.strip() != ""]

    i = 0
    resultados = []

    while i < len(linhas):
        comando = linhas[i].strip().lower()
        i += 1

        if comando == "+":
            p = construirPolinomio(analisarLinhaPolinomio(linhas[i])); i += 1
            q = construirPolinomio(analisarLinhaPolinomio(linhas[i])); i += 1
            r = p + q
            resultados.append(f"Soma: p(x)+q(x) = {r}")

        elif comando == "-":
            p = construirPolinomio(analisarLinhaPolinomio(linhas[i])); i += 1
            q = construirPolinomio(analisarLinhaPolinomio(linhas[i])); i += 1
            r = p - q
            resultados.append(f"Subtração: p(x)-q(x) = {r}")

        elif comando == "*":
            p = construirPolinomio(analisarLinhaPolinomio(linhas[i])); i += 1
            q = construirPolinomio(analisarLinhaPolinomio(linhas[i])); i += 1
            r = p * q
            resultados.append(f"Multiplicação: p(x)*q(x) = {r}")

        elif comando == "g":
            p = construirPolinomio(analisarLinhaPolinomio(linhas[i])); i += 1
            resultados.append(f"Grau do polinômio {p}: {p.grau()}")

        elif comando == "t":
            p = construirPolinomio(analisarLinhaPolinomio(linhas[i])); i += 1
            resultados.append(f"Tamanho do polinômio {p}: {p.tamanho()}")

        elif comando == "p":
            p = construirPolinomio(analisarLinhaPolinomio(linhas[i])); i += 1
            resultados.append(f"Polinômio: {p}")

        elif comando == "a":
            x = float(linhas[i]); i += 1
            p = construirPolinomio(analisarLinhaPolinomio(linhas[i])); i += 1
            valor = p.avaliar(x)
            resultados.append(f"p({formatarNumero(x)}) = {formatarNumero(valor)}   [p(x) = {p}]")

        else:
            resultados.append(f"Comando desconhecido na linha {i}: '{comando}'")

    return resultados

def main():
    caminho = sys.argv[1] if len(sys.argv) > 1 else "entrada.txt"
    resultados = processarArquivo(caminho)
    for r in resultados:
        print(r)


if __name__ == "__main__":
    main()
