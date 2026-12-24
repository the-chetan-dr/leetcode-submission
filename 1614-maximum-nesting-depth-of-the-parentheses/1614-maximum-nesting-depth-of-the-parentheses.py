class Solution:
    def maxDepth(self, s: str) -> int:
        curr_d = 0
        max_d = 0

        for br in s:
            if br == "(":
                curr_d += 1
                max_d = max(max_d, curr_d)
            elif br == ")":
                curr_d -= 1

        return max_d