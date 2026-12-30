class Node:
    def __init__(self , data):
        self.data = data
        self.next = None


def hasCycle1(head):
    visited = set()
    current = head

    while current is not None:

        if current in visited:
            return True

        visited.add(current)
        current = current.next

    return False

def hasCycle2(head):
    slow = head
    fast = head

    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            return True

    return False

n1 = Node(10)
n2 = Node(20)
n3 = Node(30)
n4 = Node(40)

n1.next = n2
n2.next = n3
n3.next = n4
n4.next = n2
head = n1

ans = hasCycle2(head)

print(ans)