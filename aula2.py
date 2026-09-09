def pilha():
    n = 0
    vetor = []
    for i in range(0,11):
        vetor.append(i)
    for i in range(0,10):
        x = vetor.pop()
        print(x)
pilha()

def deque():
    n = 0
    vetor = []
    for i in range(0,11):
        vetor.append(i)
    for i in range(0,5):
        x = vetor.pop()
        print(x)
        x = vetor.pop(0)
        print(x)
deque()

def fila():
    n = 0
    vetor = []
    for i in range(0,11):
        vetor.append(i)
    for i in range(0,10):
        x = vetor.pop(0)
        print(x)
fila()

