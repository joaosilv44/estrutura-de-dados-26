class Fila():
    def __init__(self):
        self.elementos = []

    def mostrarFila(self):
        print(self.elementos)

    def enfileirar(self, elemento):
        self.elementos.append(elemento)
        self.mostrarFila()

    def desenfileirar(self):
        if not self.vazia():
            self.elementos.pop(0)
            self.mostrarFila()
        return None

    def frente(self):
        if not self.vazia():
            return self.elementos[0]
        return None

    def vazia(self):
        return len(self.elementos) == 0

    def tamanho(self):
        return len(self.elementos)

    def tamanho(self):
        return len(self.elementos)

fila = Fila()

fila.enfileirar(10)
fila.enfileirar(20)
fila.enfileirar(30)

print(fila.desenfileirar())  
print(fila.desenfileirar()) 