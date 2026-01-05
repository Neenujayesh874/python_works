class ClosestNumberToZero:

    def solution(self,arr):

        closest_number=arr[0]

        # for i in range(1,len(arr)):

        #     if abs(arr[i])<abs(closest_number):

        #         closest_number=arr[i]

        #     elif arr[i]==abs(closest_number):

        #         closest_number=abs(arr[i])

        # return closest_number
    
    
        for num in arr:

            if abs(num)<abs(closest_number):

                closest_number=num

        if closest_number<0 and abs(closest_number) in arr:

            return abs(closest_number)
            
        else:

            return closest_number
    

closest_instance=ClosestNumberToZero()

print(closest_instance.solution([-2,-3,2,3,4]))