# Taking input in python

arr = [12,13,14,15,16]

min = arr[0]
smin = float('inf')
for i in arr :
    if(i < min):
        smin = min
        min = i
        
    elif i < smin and i != min :
        smin = i
    
print(smin)
       
    