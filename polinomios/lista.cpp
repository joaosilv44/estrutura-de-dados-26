#include <iostream>
using namespace std;

class Node
{
    public:
        int data;
        Node *next;
        Node(int x)
        {
            data = x;
            next = NULL;
        }
};

void insert(Node *&head, int x)
{
    Node *p = new Node(x);
    if (head == NULL)
    {
        head = p;
    }
    else
    {
        Node *start = head;
        while (start->next != NULL)
        {
            start = start->next;
        }
        start->next = p;
    }
}

int main()
{
    Node *head = NULL;
    insert(head, 1);
    insert(head, 2);
    insert(head, 3);
    insert(head, 4);
    insert(head, 5);
    Node *start = head;
    while (start != NULL)
    {
        cout << start->data << " ";
        start = start->next;
    }
    return 0;
}

main(

);