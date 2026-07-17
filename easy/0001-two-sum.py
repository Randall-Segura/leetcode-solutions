# Problem: Two Sum
# Difficulty: Easy
# Topic: Arrays, Hash Table
# Time Complexity: O(n)
# Space Complexity: O(n)


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Create an empty dictionary to store numbers and their indices
        storage = {}

        # Iterate through the list using each index
        for i in range(len(nums)):
            # Check if the number needed to reach the target is already stored
            if target-nums[i] in storage:
                #Return the stored index and the current index
                return [storage[target-nums[i]],i]
            # Store the current number as the key and its index as the value
            storage[nums[i]] = i
