class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        stack = []
        zipped = sorted(zip(position, speed), reverse=True)
        for p, s in zipped:
            time = (target - p) / s
            if len(stack) == 0:
                stack.append(time)
            else:
                prev_time = stack[-1]
                if prev_time < time:
                    stack.append(time)
        return len(stack)
