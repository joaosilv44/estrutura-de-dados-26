class Pilha():
    def __init__(self):
        self.elementos = []

    def mostrarPilha(self):
        print(self.elementos)

    def empilhar(self, elemento):
        self.elementos.append(elemento)
        self.mostrarPilha()

    def desempilhar(self):
        if not self.vazia():
            self.elementos.pop()
            self.mostrarPilha()
        return None
    
    def topo(self):
        if not self.vazia():
            return self.elementos[-1]
        return None

    def vazia(self):
        return len(self.elementos) == 0

    def tamanho(self):
        return len(self.elementos)

    def verificar_expressao(self, expressao):
        self.tamanho = 0
        
        pares = {")": "(", "}": "{", "]": "["}

        for caractere in expressao:
            if caractere in "({[":
                self.empilhar(caractere)
            elif caractere in ")}]":
                if self.tamanho == 0:
                    return "Não balanceada"
                topo = self.desempilhar()
                if topo != pares[caractere]:
                    return "Não balanceada"

        return self.tamanho == 0

expressao = "()"
entrada = expressao.split(" ")
pilha = Pilha()
pilha.empilhar(entrada)
pilha.mostrarPilha()
print(pilha.verificar_expressao(entrada))