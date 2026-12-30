class Node : 
    def __init__(self ,data):
        self.data = data
        self.next = None

class SinglyLL:
    def __init__(self):
        self.head = None
        self.count = 0 

    def append(self , data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node

        else:
            current = self.head
            while current.next is not None:
                current = current.next

            current.next = new_node

        self.count+=1


    def insert_at_first(self , data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node

        else:
            new_node.next = self.head
            self.head = new_node

        self.count+=1

    def insert_at_specific_position(self , pos , data):

        if pos < 0 or pos > self.count:
            print("Invalid position")
            return

        if pos==0:
            self.insert_at_first(data)
            return
        
        new_node = Node(data)

        i = 0 
        current = self.head
        prev = None

        while(i < pos and current is not None) :
            prev = current
            current = current.next
            i+=1

        prev.next = new_node
        new_node.next = current
        self.count+=1

    def display(self):
        current = self.head

        while current is not None:
            print(current.data , end = " -> ")
            current = current.next

        print(None)

    def delete_at_first(self):

        if self.head is None:
            print('LL is empty')
            return
        
        self.head = self.head.next
        self.count-=1

    def delete_last_node(self):
        if self.head is None:
            print("Linked List is empty")
            return

        if self.head.next is None:
            self.head = None
            self.count-=1
            return
        
        current = self.head
        prev = None 

        while current.next is not None:
            prev = current
            current = current.next

        prev.next = None
        self.count-=1

    def delete_at_specific_pos(self,pos):
        if self.head is None:
            print("Linked List is Empty")
            return

        if pos == 0 :
            self.delete_at_first()
            return

        if pos == self.count - 1:
            self.delete_last_node()

            return

        current = self.head
        prev = None
        i=0
        while i < pos:
            prev = current
            current = current.next
            i+=1

        if current.next is not None:
            prev.next = current.next
            self.count-=1
            return
        prev.next = None
        self.count-=1

ll = SinglyLL()
ll.append(10)
ll.append(20)
ll.append(30)
ll.append(40)

ll.display()

ll.insert_at_first(5)

ll.display()

ll.insert_at_specific_position(2 , 15)
ll.display()