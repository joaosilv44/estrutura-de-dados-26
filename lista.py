class Node:
    """
    Classe nó, que recebe o coeficiente, o grau do polinômio e aponta para o próximo nó.
    """
    def __init__(self, coefficient, degree):
        self.coefficient = coefficient
        self.degree = degree
        self.next = None

    def __del__(self):
        """
        Destrutor.
        """
        pass

class LinkedList:
    """
    Classe de lista ordenada, aponta para a e implementa alguns métodos de manipulação.
    """
    def __init__(self):
        self.head = None

    def getNext(self, node):
       """
       Retorna o próximo nó.
       """
       return node.next if node else None

    def getValue(self, node):
        """
        Retorna o coeficiente e o grau do nó.
        """
        return (node.coefficient, node.degree) if node else None

    def changeNode(self, node, new_coefficient, new_degree):
        """
        Altera os valores de um nó.
        """
        if node:
            self.delete(node.coefficient, node.degree)
            self.insert(new_coefficient, new_degree)

    def size(self):
        """
        Método que utiliza um contador que começa em zero e um ponteiro auxiliar que aponta para a cabeça da lista. O while percorre a lista até encontrar None e incrementa 1 ao contador a cada visita. Ao fim, retorna o número obtido em count.
        """
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count

    def exist(self, coefficient, degree):
        """Usando o método search verifica se os coeficiente e o grau informado existem na lista """
        return self.search(coefficient, degree) is not None

    def showAll(self):
        current = self.head #current refencia a cabeça
        if not current: 
            print("Lista vazia!")
            return

        elementos = []
        while current: #enquanto current não for None
            elementos.append(f"({current.coefficient}, {current.degree})")
            current = current.next
        print("->" .join(elementos))

    def search(self, coefficient, degree):
        """
        Recebe o coeficiene e grau, percorre os nós e verificam se acham um nó com coeficiente e grau equivalentes aos da busca.
        """
        current = self.head
        while current:
            if current.coefficient == coefficient and current.degree == degree:
                return current
            current = current.next
        return None

    def insert(self, coefficient, degree):
        """
        Inseção de nós com verificação se o novo nó será o head da lista encadeada.
        """
        new_node = Node(coefficient, degree)

        if self.head is None or self.head.coefficient > new_node.coefficient: #Se a head for None ou o coeficiente dela for maior que o do novo nó
            new_node.next = self.head
            self.head = new_node
            return

        current = self.head
        while current.next and current.next.coefficient < new_node.coefficient:
            current = current.next

        new_node.next = current.next
        current.next = new_node

    def delete(self, coefficient, degree):
        """
        Com ajuda de um ponteiro auxiliar que aponta para o anterior ele consegue apagar um nó do meio sem perder a ligação entre os nós que ficarão.
        """
        current = self.head
        previous = None

        while current:
            if current.coefficient == coefficient and current.degree == degree:
                if previous == None:
                    self.head = current.next
                else:
                    previous.next = current.next
                del current
                return True
            previous = current
            current = current.next
        return False

def main():
    lista = LinkedList()
    
    lista.insert(5, 10)
    lista.insert(2, 20)
    lista.insert(8, 30)
    lista.insert(1, 40)
    lista.showAll()  # Esperado: (1, 40) -> (2, 20) -> (5, 10) -> (8, 30)

if __name__ == "__main__":
    main()