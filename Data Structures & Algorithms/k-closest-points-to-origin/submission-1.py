class Point:
    def __init__(self,x,y):
        self.x=x
        self.y=y
    def __lt__(self,other: Point):
        return (self.x**2 + self.y**2) < (other.x**2 + other.y**2) 




class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap=[]
        for point in points:
            heapq.heappush(heap,Point(point[0],point[1]))
        res=[]
        for i in range(k):
            p = heapq.heappop(heap)
            res.append([p.x,p.y])
        return res

            
