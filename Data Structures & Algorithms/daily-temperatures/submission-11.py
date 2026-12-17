class Solution:
    def dailyTemperatures(self, temp: List[int]) -> List[int]:
        res=[0]*len(temp)
        st=[]
        for i in range(len(temp)):
            while st and st[-1][0]<temp[i]:
                val,ind=st.pop()
                res[ind]=i-ind
            st.append((temp[i],i))
        return res
