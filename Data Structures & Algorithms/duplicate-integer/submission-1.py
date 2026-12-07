class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numbers = {}
        for i in range(len(nums)):
            number = nums[i]
            if number in numbers:
                return True
            else:
                numbers[number] = 1
        return False

    