arr=[100,200,300,110,210,200,110,110,100]

new_array=[]

for num in arr:
        
    if arr.count(num)>1 and num not in new_array:

        new_array.append(num)

print(new_array)



