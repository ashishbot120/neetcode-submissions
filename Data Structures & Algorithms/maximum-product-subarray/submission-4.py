class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        maxProd = nums[0]
        minProd = nums[0]
        result = nums[0]
        for i in range(1,len(nums)):
            if nums[i] < 0:
                maxProd,minProd = minProd,maxProd
            maxProd = max(nums[i],nums[i]*maxProd)
            minProd = min(nums[i],nums[i]*minProd)
            result = max(result,maxProd)
        return result