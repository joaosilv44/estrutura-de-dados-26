from lista import Node, LinkedList

class Polinomio(LinkedList):
    def __init__(self):
        super().__init__()

    def degree(self):
        if not self.head:
            return 0
        return self.head.degree

    def evaluate(self, x):
        result = 0.0
        current = self.head
        while current:
            coefficient = current.coefficient
            degree = current.degree
            result += coefficient * (x**degree)
            current = current.next
        return result


    def simplify(self):
        current = self.head

        while current and current.next:
            if current.degree == current.next.degree:
                current.coefficient += current.next.coefficient
                current.next = current.next.next
            else:
                current = current.next

        while self.head and self.head.coefficient == 0:
            self.head = self.head.next

        current = self.head
        while current and current.next:
            if current.next.coefficient == 0:
                current.next = current.next.next
            else:
                current = current.next

    def __add__(self, another):
        result = Polinomio()

        current = self.head
        while current:
            result.insert(current.coefficient, current.degree)
            current = current.next

        current = another.head
        while current:
            result.insert(current.coefficient, current.degree)
            current = current.next

        result.simplify()
        return result

    def __sub__(self, another):
        result = Polinomio()

        current = self.head
        while current:
            result.insert(current.coefficient, current.degree)
            current = current.next

        current = another.head
        while current:
            result.insert(-current.coefficient, current.degree)
            current = current.next  

        result.simplify()
        return result

    def __mul__(self, another):
        pass