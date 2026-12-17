class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        arr=[(pos,sp) for pos,sp in zip(position,speed)]
        st=[]
        arr=sorted(arr)
        for pos,sp in arr[::-1]:
            val=(target-pos)/sp
            st.append(val)
            if len(st)>=2 and st[-1]<=st[-2]:
                st.pop()
        return len(st)
            
