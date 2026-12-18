class Node:
    
    def __init__(self, value:int|str, next:'Node'|None = None) -> 'Node':
        self.value = value
        self.next = next
        
    def __str__(self):
        return f"< VAL: {self.value} >"
        
class CircularLinkedList:
    def __init__(self, head:Node|None = None):
        self.head = head
        
    def add_node(self, val):
        new_node = Node(val)
        if not self.head:
            self.head = new_node
            return
        curr = self.head
        while curr.next and curr.next != self.head:
            curr = curr.next
        curr.next = new_node
        new_node.next = self.head
        return
        
    def iterate(self):
        if not self.head:
            return None
        print(self.head.value)
        curr = self.head.next
        if not curr: # only have 1 node
            return None
        while curr != self.head:
            print(curr.value)
            curr = curr.next
        return None
    
cll = CircularLinkedList()
for val in ["Nick", "Jesse", "Francisco", "Saipher", "Kevin"]:
    cll.add_node(val)
    
# cll.iterate()
print(cll.head.next.next.next.next.next) #loops back