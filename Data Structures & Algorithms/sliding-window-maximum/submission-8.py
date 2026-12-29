class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # res=[]
        # q=[]
        # l=0
        # for r in range(len(nums)):
        #     while q and nums[q[-1]] < nums[r]:
        #         q.pop()
        #     q.append(r)
        #     # print(q)
        #     if q[0] < l:
        #         q.pop(0)
        #     if (r-l+1)>=k:
        #         res.append(nums[q[0]])
        #         l+=1           
        # return res   

        res = []
        q=[]
        l=0
        for r in range(len(nums)):
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)
            if q[0]<l:
                q.pop(0)
            if (r-l+1) >=k:
                res.append(nums[q[0]])
                l+=1
        return res    