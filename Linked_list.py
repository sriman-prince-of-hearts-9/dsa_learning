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

#Insertion at arbitrary position
def insert_after(current, val):
    new_node = ListNode(val)
    new_node.next = current.next
    current.next = new_node

#Deleting the first node

if head is not None:
    head = head.next

#Deleting a node by value
def delete_node(head, target):
    if head is None:
        return None
    if head.val == target:
        return head.next
    current = head
    while current.next is not None and current.next.val != target:
        current = current.next
    if current.next is not None:
        current.next = current.next.next
    return head

#Delete all occurences of the target value
def delete_all(head, target):
    dummy = ListNode(0, head)
    current = dummy

    while current.next is not None:
        if current.next.val == target:
            current.next = current.next.next
        else:
            current = current.next
    return dummy.next


#Double Linked List
class DoubleyListNode:
    def __init__(self,val: int):
        self.val = val
        self.next = None
        self.prev = None

#Circular Linked List
class CircularListNode:
    def __init__(self, val:int):
        self.val =val
        self.next = self #Inititally points to itself

#Reverse a linked list
def reverse(head):
    prev = None
    curr= head

    while curr is not None:
        nxt = curr.next
        curr.next = prev
        prev = curr
        curr = nxt

    return prev




























