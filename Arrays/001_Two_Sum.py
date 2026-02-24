"""
Problem: Two Sum
Link: https://leetcode.com/problems/two-sum/description/?envType=problem-list-v2&envId=wp85d3t
Difficulty: Easy

Time Complexity: O(n²)
Space Complexity: O(1)

"""
class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        for i in range (len(nums)):
            for j in range (i+1, len(nums)):
                if nums[i] + nums[j] == target:
                    return [i,j]
