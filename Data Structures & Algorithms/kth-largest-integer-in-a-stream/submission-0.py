import heapq
class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.kheap=[]
        self.k=k
        for num in nums:
            self.add(num)


        

    def add(self, val: int) -> int:
        # if kheap is not full 
        if(self.k > len(self.kheap)):
            heapq.heappush(self.kheap,val)
        elif(val > self.kheap[0]):
            #kheap is full and val > kth largest -> heap push!
            heapq.heappushpop(self.kheap,val)
        return self.kheap[0]



