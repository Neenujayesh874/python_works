arr=[100,200,300,110,210,200,110,110,100]

new_array=[]

arr.sort()

print(arr)

for l in range(0,len(arr)):

    for r in range(l+1,len(arr)):

        if arr[r]-arr[l]==0 and arr[r] not in new_array:

            new_array.append(arr[r])
     
print(new_array)