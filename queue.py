# #Queue implementation using array
# class ArrayQueue:
#     def __init__(self, capacity:int):
#         self.capacity = capacity
#         self.arr = [0]*capacity
#         self.front = 0
#         self. rear = 0
#         self.size = 0

#     def enqueue(self,x:int)->None:
#         if self.size == self.capacity:
#             raise Exception("Queue is full")
#         self.arr[self.rear] = x
#         self.rear = (self.rear + 1) % self.capacity
#         self.size += 1

#     def dequeue(self)-> int:
#         if self.size == 0:
#             raise Exception("Queue is empty")
#         val = self.arr[self.front]
#         self.front = (self.front + 1)%self.capacity
#         self.size -= 1
#         return val

#     def is_empty(self) -> bool:
#         return self.size == 0

#     def is_full(self) -> bool:
#         return self.size == self.capacity



# #Queue implementation using linked list
# class LinkQueue:
#     class Node:
#         def __init__(self, val:int):
#             self.val = val
#             self.next = None

#     def __init__(self):
#         self.head = None
#         self.tail = None

#     def enqueue(self, x:int) -> None:
#         new_node = self.Node(x)
#         if self.tail is not None:
#             self.tail.next = new_node
#             self.tail = new_node
#         else:
#             self.head = new_node
#             self.tail = new_node

#     def dequeue(self) -> int:
#         if self.head is None:
#             raise Exception("Queue is empty")
#         val = self.head.val
#         self.head = self.head.next
#         if self.head is None:
#             self.tail = None
#         return val


#Queue implementation using collections.deque
from collections import deque

class Queue:
    def __init__(self):
        self.queue = deque()
