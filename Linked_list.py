class ListNode:
    def __init__(self, val: int = 0,next: 'ListNode' = None):
        self.val = val
        self.next = next

head = ListNode(10)
head.next = ListNode(20)
head.next.next = ListNode(30)

#traversal
current = head
while current is not None:
    print(current.val)
    current = current.next

#searching
def contains(head, target):
    current = head
    while current is not None:
        if current.val == target:
            return True
        current = current.next
    return False

#Insertion at start
new_node = ListNode(5)
new_node.next = head
head = new_node 

#Insertion at End
def insert_at_end(head, val):
    new_node = ListNode(val)
    if head is None:
        return new_node
    current = head
    while current.next is not None:
        current = current.next
    current.next = new_node
    return head









