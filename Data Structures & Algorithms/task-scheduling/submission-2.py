class Task:
    def __init__(self,name,freq):
        self.name=name
        self.remain=freq # number of this task left in the system
        self.expect=0 # if in queue it expect to be run on timer
    def isFinished(self):
        return self.remain == 0
    def process(self):
        self.remain-=1
    def __lt__(self,other):
        return self.remain<other.remain
    def __repr__(self):
        return f"Task name{self.name} remain {self.remain} expect {self.expect}"
    def __str__(self):
        return f"name{self.name} remain {self.remain}"
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        hashmap={}
        for each in tasks:
            if each not in hashmap:
                hashmap[each]=1
            else:
                hashmap[each]+=1
        maxheap=[]
        for key in hashmap:
            t=Task(key,hashmap[key])
            heapq.heappush_max(maxheap,t)
        #print(maxheap)
        q=deque()
        order=[] # debugging purpose
        cpucycle=0
        while(len(maxheap)>0 or len(q)>0):
        
            if(len(q)>0):
                # every cycle we need to first check if anything in the queue is ready to be execute
                t=q[0]
                if(t.expect == cpucycle):
                    #print(f"cpucycle {cpucycle}, we can put this back to heap {t}")
                    t.expect=0
                    q.popleft()
                    heapq.heappush_max(maxheap,t)
                    #print(f"cpucycle {cpucycle}, now heap looks like {maxheap}")


            if(len(maxheap)>0):
                # we can execute the task!
                t=heapq.heappop_max(maxheap)
                #print(f" cpucycle {cpucycle}:execute task{t}")
                order.append(t.name)
                t.process()
                if(not t.isFinished()):
                    #print(f"cpucycle {cpucycle}: task not finished put it in queue")
                    t.expect=cpucycle+n+1 
                    q.append(t)
                
            elif(len(maxheap)==0):
                # need to idle!
                #print(f"cpucycle {cpucycle}: no task to execute! idle")
                order.append("idle")
            #print(f"{cpucycle}: Finish every thing for this cycle: heap {maxheap}, queue {q}")
            cpucycle+=1
        #print(order)
        #print(cpucycle)





        return cpucycle
        





        