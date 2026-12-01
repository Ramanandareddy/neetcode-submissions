class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset=set(nums)
        res=float('-inf')
        for i in numset:
            if i-1 not in numset:
                l=0
                while i+l in numset:
                    l+=1
                res=max(res,l)
        return res if float('-inf')!=res else 0

