# # def getAlt(arr):
# #     res = []

# #     for i in range(0,len(arr),2):
# #         res.append(arr[i])
# #     return res

# # if __name__=="__main__":
# #     arr = [10,20,30,40,50]
# #     res = getAlt(arr)
# #     print(" ".join(map(str,res)))

# # Recursive Python Program to print alternate elements
# # of the array

# # Recursive function to store all alternate elements

# # def getAlternatesRec(arr, idx, res):
# #     if idx < len(arr):
# #         res.append(arr[idx])
# #         getAlternatesRec(arr, idx + 2, res)

# # def getAlternates(arr):
# #     res = []
# #     getAlternatesRec(arr, 0, res)
# #     return res

# # if __name__=="__main__":
# #     arr = [10, 20, 30, 40, 50]
# #     res = getAlternates(arr)
# #     print(" ".join(map(str, res)))




# #Inserting an element
# def insert(arr,size,index,value):
#     for i in range(size,index,-1):
#         arr[i] = arr[i-1]
#     arr[index] = value
#     return size + 1

# #Deleting an element
# def delete(arr,size,index):
#     for i in range(index,size -1):
#         arr[i] = arr[i+1]
#     return size - 1


# #Reverse an array
# def reverse(arr):
#     n = len(arr)
#     l=0
#     r=n-1
    
#     while l<r:
#         arr[l],arr[r] = arr[r],arr[l]
#         l+=1
#         r-=1
#     return arr

# #Rotate array
# def rotate(arr,k):
#     n = len(arr)
#     k = k % n

#     def reverse(l,r):
#         while l<r:
#             arr[l],arr[r] = arr[r],arr[l]
#             l+=1
#             r-=1

#         reverse(0,n-1)
#         reverse(0,k-1)
#         reverse(k,n-1)

# #Reverse group array
# def revarr(arr,k):
#     i = 0
#     n = len(arr)

#     while i<n:
#         left = i
#         right = min(i+k-1,n-1)

#         while left<right:
#             arr[left],arr[right] = arr[right],arr[left]
#             left+=1
#             right-=1

#         i += k
#     return arr


from collections import deque
arr = deque([10,20,30,40,50])
n= len(arr)
arr.rotate(-2)
print(arr)