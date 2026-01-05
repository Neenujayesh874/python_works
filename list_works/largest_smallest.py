numbers=[98,45,109,546,56,34,198,76]

largest=0

smallest=1000

for i in range(0,len(numbers)):

    if numbers[i]>largest:

        largest=numbers[i]

    if numbers[i]<smallest:

        smallest=numbers[i]

print("largest element:",largest)

print("smallest element:",smallest)