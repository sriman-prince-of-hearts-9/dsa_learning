# def getAlt(arr):
#     res = []

#     for i in range(0,len(arr),2):
#         res.append(arr[i])
#     return res

# if __name__=="__main__":
#     arr = [10,20,30,40,50]
#     res = getAlt(arr)
#     print(" ".join(map(str,res)))

# Recursive Python Program to print alternate elements
# of the array

# Recursive function to store all alternate elements

# def getAlternatesRec(arr, idx, res):
#     if idx < len(arr):
#         res.append(arr[idx])
#         getAlternatesRec(arr, idx + 2, res)

# def getAlternates(arr):
#     res = []
#     getAlternatesRec(arr, 0, res)
#     return res

# if __name__=="__main__":
#     arr = [10, 20, 30, 40, 50]
#     res = getAlternates(arr)
#     print(" ".join(map(str, res)))




#Inserting an element
def insert(arr,size,index,value):
    for i in range(size,index,-1):
        arr[i] = arr[i-1]
    arr[index] = value
    return size + 1

#Deleting an element
def delete(arr,size,index):
    for i in range(index,size -1):
        arr[i] = arr[i+1]
    return size - 1