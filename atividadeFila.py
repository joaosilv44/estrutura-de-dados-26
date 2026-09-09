from lista import LinkedList, Node

lista1 = LinkedList()
lista2 = LinkedList()

class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

def validar_lista(no: ListNode) -> int:
    contador = 0
    while no:
        contador += 1
        if not (-100 <= no.val <= 100):
            raise ValueError(f"Valor {no.val} fora do intervalo permitido (-100 a 100).")
        
        if contador > 50:
            raise ValueError("A lista excede o limite máximo de 50 elementos.")
            
        no = no.next
    return contador

def merge_two_lists(list1: ListNode, list2: ListNode) -> ListNode:
    validar_lista(list1)
    validar_lista(list1)

    zero = ListNode(0)
    atual = zero

    while list1 and list2:
        if list1.val <= list2.val:
            atual.next = list1
            list1 = list1.next
        else:
            atual.next = list2
            list2 = list2.next
        atual = atual.next

    atual.next = list1 if list1 else list2

    return zero.next

def imprimir_lista(no):
    """Percorre a lista encadeada e imprime no formato: 1 -> 1 -> 2 -> None"""
    while no:
        print(no.val, end=" -> ")
        no = no.next
    print("None")


# Teste 1: [1, 2, 4] e [1, 3, 4]
l1 = ListNode(1, ListNode(2, ListNode(4)))
l2 = ListNode(1, ListNode(3, ListNode(4)))

resultado = merge_two_lists(l1, l2)

print("Resultado do Teste 1:")
imprimir_lista(resultado)
