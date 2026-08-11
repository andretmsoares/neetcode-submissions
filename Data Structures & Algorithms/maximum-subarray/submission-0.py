class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        atual = nums[0]
        maior = nums[0]

        for i in range(1, len(nums)):
            atual = max(nums[i], atual + nums[i])
            maior = max(maior, atual)

        return maior