class Solution:
    def trap(self, height: List[int]) -> int:
        trapped = 0
        l = 0
        r = len(height) - 1
        l_max = height[l]
        r_max = height[r]
        if not height:
            return 0
        while l < r:
            if l_max > r_max:
                r -= 1
                r_max = max(r_max, height[r])
                trapped += r_max - height[r]
            elif l_max <= r_max:
                l += 1
                l_max = max(l_max, height[l])
                trapped += l_max - height[l]
        return trapped
