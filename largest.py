# Taking input in python

num = int(input("Enter the value : "))
arr = []

for i in range(num):
    n = int(input("Enter : "))
    arr.append(n)
    
print(arr)

max = arr[0]
for i in arr :
    if(i > max ):
        max = i
        
print(arr)
print(max)