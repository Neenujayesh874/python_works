def average_list(numbers):

    sum=0

    for num in numbers:

        sum+=num
    
    avg=sum/len(numbers)

    return avg

print(average_list([1,2,3,4,5]))

print(average_list([2,4,6,8,10,12]))