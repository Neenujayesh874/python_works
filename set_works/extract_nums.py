nums = [1,2,2,3,4,4,5]

new_set=set(nums)

duplicates_set=set(n for n in nums if nums.count(n)>1)

result_set=new_set.difference(duplicates_set)

print(result_set)
