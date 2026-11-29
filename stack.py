#Stack using Array

# class ArrayStack:
#     def __init__(self, size:int):
#         self.stack = [0] * size
#         self.top = -1
#         self.capacity = size

#     def push(self, value: int) -> None:
#         if self.top == self.capacity - 1:
#             print("Stack Overflow")
#             return 
#         self.top+=1
#         self.stack[self.top] = value

#     def pop(self) -> int:
#         if self.top == -1:
#             print("stack Underlow")
#             return -1
#         value = self.stack[self.top]
#         self.top -= -1
#         return value

#     def peek(self) -> int:
#         if self.top == -1:
#             print("stack is empty")
#             return -1
#         return self.stack[self.top]

#     def isEmpty(self) -> bool:
#         return self.top == -1

# stack = []

# stack.append(1)
# stack.append(2)
# stack.append(3)

# removed = stack.pop() 
# print(removed)   # 3
# top = stack[-1]        
# print(top)  # 2
# empty = len(stack) == 0
# print(empty)


























