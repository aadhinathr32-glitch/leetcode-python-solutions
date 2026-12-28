class Solution:
    def largestCombination(self, candidates: list[int]) -> int:
        ans = 0

        # candidates[i] <= 10^7, so 24 bits are sufficient.
        for bit in range(24):
            count = 0
            mask = 1 << bit

            for num in candidates:
                if num & mask:
                    count += 1

            ans = max(ans, count)

        return ans


if __name__ == "__main__":
    solution = Solution()
    assert solution.largestCombination([16, 17, 71, 62, 12, 24, 14]) == 4
    assert solution.largestCombination([8, 8]) == 2
    print("All sample tests passed.")
