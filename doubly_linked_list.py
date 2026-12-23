class Node:
    
    def __init__(
            self, 
            value:int|str, 
            next:'Node'|None = None,
            prev:'Node'|None = None
        ) -> 'Node':
        self.value = value
        self.next = next
        self.prev = prev
        
    # def __str__(self):
    #     return f"< VAL: {self.value} | NEXT: {self.next} | PREV {self.prev}>"
        
class DoublyLinkedList:
    def __init__(self, head:Node|None = None):
        self.head = head
        
    def add_node_end(self, val):
        new_node = Node(val)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next:
            curr = curr.next
        curr.next = new_node
        new_node.prev = curr
        return
    
    def add_node_start(self, val):
        new_node = Node(val)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        new_node.next = curr
        curr.prev = new_node
        self.head = new_node
        return
        
    def iterate_forward(self):
        if not self.head:
            return None
        curr = self.head
        while curr:
            print(curr.value)
            curr = curr.next
        return None
    
dll = DoublyLinkedList()
for val in range(1,6):
    if not val % 2:
        dll.add_node_end(val)
    else:
        dll.add_node_start(val)
dll.iterate_forward()
# print(dll.head)