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
    
    def delete_node(self, val):
        if not self.head:
            return
        curr = self.head
        # if val to delete is head node
        if curr.value == val:
            while curr.next:
                if curr.next == self.head:
                    # covers edge case where ll is comprised of just 1 node to be deleted
                    if curr == self.head:
                        self.head = None
                        return
                    curr.next = self.head.next
                    self.head = curr.next
                    return
                curr = curr.next
        while curr.next and curr.next != self.head:
            prev = curr
            curr = curr.next
            if curr.value == val:
                prev.next = curr.next
                return
        return
        
    
    
cll = CircularLinkedList()
for val in ["Nick", "Jesse", "Francisco", "Saipher", "Kevin"]:
    cll.add_node(val)
    
# cll.iterate()
print(cll.head.next.next.next.next.next) #loops back
print(cll.delete_node("Nick")) #None
cll_node = cll.head
while cll_node and cll_node.next != cll.head:
    cll_node = cll_node.next
    print(cll_node.next)
print(cll.delete_node("Kevin"))
cll_node = cll.head
while cll_node and cll_node.next != cll.head:
    cll_node = cll_node.next
    print(cll_node.next)