
"""
Kelvin Maher
8/28/25
"""
"""
def two_sum(nums, target):
    for i in range (len(nums)-1):
        for j in range (i+1, len(nums)):
            if nums[i] + nums[j] == target:
                return [nums[i], nums[j]]

    return []

nums = [2,15,11,7]
target = 9

print(two_sum(nums, target))
"""

def two_sum(nums, target):
    seen = {}
    for num in nums:
        if num in seen:
            return [target-num, num]
        seen [target-num] = True
    return []

nums = [11,7,3,4,8]
target = 12

print(two_sum(nums, target))