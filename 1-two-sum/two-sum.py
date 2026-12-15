class Solution(object):
    def twoSum(self, nums, target):
        lst=[]
        d=dict()

        for i in range(len(nums)):
            d[nums[i]]=i

        for i in range(len(nums)):
            x=target-nums[i]
            if(x in d.keys() and d[x]!=i):
                lst.extend([i,d[x]])
                break
        lst.sort()
        return lst
        