# Linked_List
class Node:
    def __init__ (self, val: int, next: "Node" = None):
        self.val = val
        self.next = next

head = Node(10)
head.next = Node(20)
head.next.next = Node(30)

#traversal
current = head
while current is not None:
    print(current.val)
    current = current.next

#Searching
def contains(head,target):
    current = head
    while current is not None:
        if current.val == target:
            return True
        current = current.next
    return False

#Insertion at start
new_node=Node(90)
new_node.next = head
head = new_node

#Insertion at end
def insert_at_end(head, val):
    new_node = Node(val)
    if head is None:
        return new_node
    current = head
    while current.next is not None:
        current = current.next
    current.next = new_node
    return head


#Insertion at specific position
def insert_at_pos(current, val):
    new_node = Node(val)
    if current is None:
        return new_node
    new_node.next = current.next
    current.next = new_node
    return current


#Deleting first node
if head is not None:
    head = head.next

#Deleting first by value
def delete_by_value(head, target):
    dummy = Node(0)
    dummy.next = head
    current = dummy

    while current.next is not None:
        if current.next.val == target:
            current.next = current.next.next
            break 
        current = current.next

    return dummy.next

#deleting first occurence by value
def delete_f(head,target):
    dummy = Node(0)
    dummy.next = head
    current = dummy

    while current.next is not None:
        if current.next.val == target:
            current.next = current.next.next
            break
        current = current.next 

#deleting all occurences by value
def delete_all(head,target):
    dummy = Node(0,head)
    dummy.next = head
    current = dummy

    while current.next is not None:
        if current.next.val == target:
            current.next = current.next.next
        else:
            current = current.next
    return dummy.next














