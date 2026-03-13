# Taking input in python

arr = [12,13,14,15,16]

max = arr[0]
smax = max
for i in arr :
    if(i > max):
        smax = max
        max = i
    elif i > smax and smax != i :
        smax = i
        
print(smax)
    