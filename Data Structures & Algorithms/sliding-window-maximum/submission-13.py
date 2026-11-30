class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # DECREASE
        l, q, res = 0, deque(), []
        for r in range(len(nums)):
            while q and nums[q[-1]] < nums[r]:
                # POP BACK
                q.pop()
            q.append(r)
            if l > q[0]:
                # POP FRONT
                q.popleft()
            if r + 1 >= k:
                # APPEND
                res.append(nums[q[0]])
                l += 1
        return res
            
        
        