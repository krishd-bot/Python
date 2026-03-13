# Taking input in python

arr = [12,13,14,15,16]

# reverse an array
# print(arr[::-1])

# We use two pointer approch
start = 0
end = len(arr)-1

while start < end :
    arr[start],  arr[end] = arr[end],  arr[start]
    start+=1
    end-=1
    
print(arr)
       
    