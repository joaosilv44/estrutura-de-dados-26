class Deque():
    def __init__(self):
        self.elementos = []

    def inserir_inicio(self, elemento):
        self.elementos.insert(0, elemento)

    def inserir_fim(self, elemento):
        self.elementos.append(elemento)

    def remover_inicio(self):
        if not self.vazia():
            return self.elementos.pop(0)
        return None

    def remover_fim(self):
        if not self.vazia():
            return self.elementos.pop()
        return None

    def vazia(self):
        return len(self.elementos) == 0

    def tamanho(self):
        return len(self.elementos)

