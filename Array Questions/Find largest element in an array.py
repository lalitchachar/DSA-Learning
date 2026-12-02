## Question First= find the largest element in an array


nums=[25,55,-67,102,34]

largest=nums[0]
n=len(nums)

for i in range(0,n):
    largest=max(largest,nums[i])

print("largest element:",largest)

## 

nums=[512,225,314,1007,7777]

largest=nums[0]
n=len(nums)

for i in range(0,n):
    largest=max(largest,nums[i])

print("largest element:", largest)