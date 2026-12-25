class Solution:
    def search(self, nums: List[int], target: int) -> int:
        t = target
        a = nums

        n = len(a)

        if n == 1 and a[0] == t:
            return 0

        L = 0; H = n - 1;

        while L <= H:
            M = (L + H) // 2
            low = a[L]
            mid = a[M]
            high = a[H]

            if mid == t:
                return M

            if low <= mid:
                if low <= t < mid:
                    H = M - 1
                else:
                    L = M + 1
            else:
                if mid <= t <= high:
                    L = M + 1
                else:
                    H = M - 1

        return -1