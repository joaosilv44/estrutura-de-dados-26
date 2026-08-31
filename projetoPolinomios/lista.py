class No:
    """
    Classe nó, que recebe o coeficiente, o grau do polinômio e aponta para o próximo nó.
    """
    def __init__(self, coeficiente, grau):
        self.coeficiente = coeficiente
        self.grau = grau
        self.proximo = None

    def __del__(self):
        """
        Destrutor.
        """
        pass

class Lista:
    """
    Classe de lista ordenada, aponta para a cabeça e implementa alguns métodos de manipulação.
    """
    def __init__(self):
        self.cabeca = None

    def obterProximo(self, no):
        """
        Retorna o próximo nó.
        """
        return no.proximo if no else None

    def obterValor(self, no):
        """
        Retorna o coeficiente e o grau do nó.
        """
        return (no.coeficiente, no.grau) if no else None

    def alterarNo(self, no, novo_coeficiente, novo_grau):
        """
        Altera os valores de um nó.
        """
        if no:
            self.excluir(no.coeficiente, no.grau)
            self.inserir(novo_coeficiente, novo_grau)

    def tamanho(self):
        """
        Método que utiliza um contador que começa em zero e um ponteiro auxiliar que aponta para a cabeça da lista. O while percorre a lista até encontrar None e incrementa 1 ao contador a cada visita. Ao fim, retorna o número obtido em contador.
        """
        contador = 0
        atual = self.cabeca
        while atual:
            contador += 1
            atual = atual.proximo
        return contador

    def existe(self, coeficiente, grau):
        """Usando o método buscar verifica se o coeficiente e o grau informados existem na lista """
        return self.buscar(coeficiente, grau) is not None

    def mostrarALL(self):
        atual = self.cabeca #atual referencia a cabeça
        if not atual:
            print("Lista vazia!")
            return

        elementos = []
        while atual: #enquanto atual não for None
            elementos.append(f"({atual.coeficiente}, {atual.grau})")
            atual = atual.proximo
        print("->".join(elementos))

    def buscar(self, coeficiente, grau):
        """
        Recebe o coeficiente e grau, percorre os nós e verifica se acham um nó com coeficiente e grau equivalentes aos da busca.
        """
        atual = self.cabeca
        while atual:
            if atual.coeficiente == coeficiente and atual.grau == grau:
                return atual
            atual = atual.proximo
        return None

    def inserir(self, coeficiente, grau):
        """
        Inserção de nós com verificação se o novo nó será a cabeça da lista encadeada.
        """
        novo_no = No(coeficiente, grau)

        if self.cabeca is None or self.cabeca.coeficiente > novo_no.coeficiente: #Se a cabeça for None ou o coeficiente dela for maior que o do novo nó
            novo_no.proximo = self.cabeca
            self.cabeca = novo_no
            return

        atual = self.cabeca
        while atual.proximo and atual.proximo.coeficiente < novo_no.coeficiente:
            atual = atual.proximo

        novo_no.proximo = atual.proximo
        atual.proximo = novo_no

    def excluir(self, coeficiente, grau):
        """
        Com ajuda de um ponteiro auxiliar que aponta para o anterior, consegue apagar um nó do meio sem perder a ligação entre os nós que ficarão.
        """
        atual = self.cabeca
        anterior = None

        while atual:
            if atual.coeficiente == coeficiente and atual.grau == grau:
                if anterior == None:
                    self.cabeca = atual.proximo
                else:
                    anterior.proximo = atual.proximo
                del atual
                return True
            anterior = atual
            atual = atual.proximo
        return False

def main():
    lista = Lista()

    lista.inserir(5, 10)
    lista.inserir(2, 20)
    lista.inserir(8, 30)
    lista.inserir(1, 40)
    lista.inserir(6, 50)
    lista.mostrarALL() 

    
if __name__ == "__main__":
    main()
