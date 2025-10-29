import heapq

class KthLargest:
    def kthLargestNum(self,nums,k):
        heap=[]

        for num in nums:
            heapq.heappush(heap,num)
            if len(heap)>k:
                heapq.heappop(heap)
        return heap[0]
    def kthSmallestNum(self,nums,k):

        return heapq.nsmallest(k,nums)[-1]

obj1=KthLargest()

if __name__=="__main__":
    k=1
    l1=[3,4,1,6,5,6]
    print(f"{k}th Largest element is:{obj1.kthLargestNum(set(l1),k)}")
    print(f"{k}th Smallest element is:{obj1.kthSmallestNum(set(l1),k)}")
