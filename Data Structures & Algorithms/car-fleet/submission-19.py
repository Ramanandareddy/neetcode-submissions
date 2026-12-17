class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        arr=[(pos,sp) for pos,sp in zip(position,speed)]
        st=[]
        arr=sorted(arr)[::-1]
        prevtime=(target-arr[0][0])/arr[0][1]
        fleet=1
        for i in range(1,len(arr)):
            currtime=(target-arr[i][0])/arr[i][1]
            if prevtime<currtime:
                fleet+=1
                prevtime=currtime

        return fleet
            
