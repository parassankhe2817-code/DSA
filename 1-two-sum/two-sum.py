class Solution(object):
    def twoSum(self, nums, target):
        lst=[]
        for i in range(len(nums)):
            x=target-nums[i]
            if(x in nums and nums.index(x)!=i):
                lst.extend([i,nums.index(x)])
                break
        lst.sort()
        return lst
        