
class NumberContainers:

    def __init__(self):
        self.index2num = {}
        self.num2index = defaultdict(list)
        self.num2removedind = defaultdict(set)

    def change(self, index: int, number: int) -> None:
        if index not in self.index2num:
            self.index2num[index] = number
            heapq.heappush(self.num2index[number], index)
            return 

        #remove existing number
        existing = self.index2num[index]
        #self.num2index[existing].remove(index) #remove the current index from the number, it is being replaced
        self.num2removedind[existing].add(index)
        #heapq.heapify(self.num2index[existing])


        #add incoming number
        self.index2num[index] = number
        if index in self.num2removedind[number]:
            self.num2removedind[number].discard(index)
        else:
            heapq.heappush(self.num2index[number],index)



    def find(self, number: int) -> int:
        heap = self.num2index[number]
        removed = self.num2removedind[number]
        
        while heap:
            if heap[0] in removed:
                removed.discard(heapq.heappop(heap))
            break
        return heap[0] if heap else -1
        
        
        


# Your NumberContainers object will be instantiated and called as such:
# obj = NumberContainers()
# obj.change(index,number)
# param_2 = obj.find(number)
