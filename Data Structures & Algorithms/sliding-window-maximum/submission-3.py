class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res=[]
        q=collections.deque()

        l,r=0,0

        while r < len(nums):
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

            # The index at top is outside window
            if l > q[0]:
                q.popleft()

            # Window size reaches 
            if (r+1) >= k:
                res.append(nums[q[0]])
                l+=1
            r+=1   
        return res        