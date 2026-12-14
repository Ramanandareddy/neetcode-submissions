class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        if n == 0:
            return 0
        lm=[0]*len(height)
        rm=[0]*len(height)
        area=0
        for i in range(1,len(height)):
            lm[i]=max(lm[i-1],height[i-1])
        for i in range(len(height)-2,-1,-1):
            rm[i]=max(rm[i+1],height[i+1])
        for i in range(len(height)):
            area+=min(lm[i],rm[i])-height[i] if min(lm[i],rm[i])>height[i] else 0
        return area