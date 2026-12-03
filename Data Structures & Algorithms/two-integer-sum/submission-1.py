class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        mpp = {}
        rem=0
        for i in range(len(nums)):
            rem = target - nums[i]
            if rem in mpp.keys():
                return [mpp[rem],i]
            mpp[nums[i]]=i
        return []       