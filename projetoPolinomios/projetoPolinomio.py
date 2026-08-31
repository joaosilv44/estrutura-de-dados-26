from lista import No, Lista

class Polinomio(Lista):
    def __init__(self):
        super().__init__()

    def inserir(self, coeficiente, grau):
        """
        Inserção de novo nó com a verificação para que a cabeça sempre seja o polinomio de maior grau.
        """
        novo_no = No(coeficiente, grau)

        if self.cabeca is None or self.cabeca.grau < novo_no.grau:
            novo_no.proximo = self.cabeca
            self.cabeca = novo_no
            return

        atual = self.cabeca
        while atual.proximo and atual.proximo.grau >= novo_no.grau:
            atual = atual.proximo

        novo_no.proximo = atual.proximo
        atual.proximo = novo_no

    def grau(self):
        if not self.cabeca:
            return 0
        return self.cabeca.grau

    def avaliar(self, x):
        resultado = 0.0
        atual = self.cabeca
        while atual:
            coeficiente = atual.coeficiente
            grau = atual.grau
            resultado += coeficiente * (x**grau)
            atual = atual.proximo
        return resultado

    def simplificar(self):
        atual = self.cabeca

        while atual and atual.proximo:
            if atual.grau == atual.proximo.grau:
                atual.coeficiente += atual.proximo.coeficiente
                atual.proximo = atual.proximo.proximo
            else:
                atual = atual.proximo

        while self.cabeca and self.cabeca.coeficiente == 0:
            self.cabeca = self.cabeca.proximo

        atual = self.cabeca
        while atual and atual.proximo:
            if atual.proximo.coeficiente == 0:
                atual.proximo = atual.proximo.proximo
            else:
                atual = atual.proximo

    def __add__(self, outro):
        resultado = Polinomio()

        atual = self.cabeca
        while atual:
            resultado.inserir(atual.coeficiente, atual.grau)
            atual = atual.proximo

        atual = outro.cabeca
        while atual:
            resultado.inserir(atual.coeficiente, atual.grau)
            atual = atual.proximo

        resultado.simplificar()
        return resultado

    def __sub__(self, outro):
        resultado = Polinomio()

        atual = self.cabeca
        while atual:
            resultado.inserir(atual.coeficiente, atual.grau)
            atual = atual.proximo

        atual = outro.cabeca
        while atual:
            resultado.inserir(-atual.coeficiente, atual.grau)
            atual = atual.proximo

        resultado.simplificar()
        return resultado

    def __mul__(self, outro):
        resultado = Polinomio()

        atual = self.cabeca
        while atual:
            outro_atual = outro.cabeca
            while outro_atual:
                coeficiente = atual.coeficiente * outro_atual.coeficiente
                grau = atual.grau + outro_atual.grau
                resultado.inserir(coeficiente, grau)
                outro_atual = outro_atual.proximo
            atual = atual.proximo

        resultado.simplificar()
        return resultado

    def paraTexto(self):
        """"""
        if not self.cabeca:
            return "0"

        termos = []
        atual = self.cabeca
        while atual:
            if atual.coeficiente != 0:
                termos.append((atual.coeficiente, atual.grau))
            atual = atual.proximo

        if not termos:
            return "0"

        def formatarCoeficiente(c):
            if float(c) == int(c):
                return str(abs(int(c)))
            return str(abs(c))

        partes = []
        for i, (coeficiente, grau) in enumerate(termos):
            sinal = "-" if coeficiente < 0 else "+"
            coef_str = formatarCoeficiente(coeficiente)

            if grau == 0:
                termo = coef_str
            elif grau == 1:
                termo = "x" if coef_str == "1" else f"{coef_str}x"
            else:
                termo = f"x^{grau}" if coef_str == "1" else f"{coef_str}x^{grau}"

            if i == 0:
                partes.append(termo if sinal == "+" else f"-{termo}")
            else:
                partes.append(f"{sinal} {termo}")

        return " ".join(partes)

    def __str__(self):
        return self.paraTexto()

    def __repr__(self):
        return self.paraTexto()
