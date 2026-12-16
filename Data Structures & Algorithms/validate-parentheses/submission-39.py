class Solution:
    def isValid(self, s: str) -> bool:
        st=[]
        mp={']':'[','}':'{',')':'('}
        for i in s:
            if i in mp.values():
                st.append(i)
            elif st and mp.keys() and st[-1]==mp[i]:
                st.pop()
            else:
                return False
        return True if not st else False