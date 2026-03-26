# Problem Statement
# You are given an integer array nums that was originally sorted in strictly ascending order but has been rotated at some unknown pivot index k. For example, [0, 1, 2, 4, 5, 6, 7] rotated at pivot index 4 becomes [4, 5, 6, 7, 0, 1, 2].
# Write a function search(nums, target) that returns the index of target in nums, or -1 if target is not present.
# Your solution must achieve O(log n) time complexity.

# Constraints
# •	1 <= nums.length <= 5000
# •	-10^4 <= nums[i] <= 10^4
# •	All values in nums are unique
# •	nums is guaranteed to have been rotated at least once
# •	-10^4 <= target <= 10^4

# Open Test Cases (Visible to Candidate)
nums = [4, 5, 6, 7, 0, 1, 2]
target = 0
# Output: 4
nums = [0, 1, 2, 4, 5, 6, 7] 
# Input:  nums = [4, 5, 6, 7, 0, 1, 2],  target = 3
# Output: -1


def rotate(nums, size, target):
    length = len(nums)
    rotate1 = nums[0:(length-size)]
    rotate2 = nums[(length-size):]
    rotate2.extend(rotate1)
    # print(rotate1)
    print("rotated list ",rotate2)

    # find index

    if target not in nums:
        return -1
    else:
        for i in range(len(nums)):
            if rotate2[i] == target:
                return i
    

print(rotate(nums, 4, 0))