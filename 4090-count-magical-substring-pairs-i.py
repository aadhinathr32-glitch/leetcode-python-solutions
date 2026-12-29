class Solution:
    def countMagicalPairs(self, s: str) -> int:
        n = len(s)
        ans = 0

        # Try every split between s[j] and s[j + 1].
        for j in range(n - 1):
            left_freq = [0] * 26
            left_counts = [0] * 27
            distinct_left = 0

            # Count left substrings ending at j by distinct characters.
            for i in range(j, -1, -1):
                index = ord(s[i]) - ord("a")

                if left_freq[index] == 0:
                    distinct_left += 1

                left_freq[index] += 1
                left_counts[distinct_left] += 1

            right_freq = [0] * 26
            distinct_right = 0

            # Extend right substrings starting at j + 1.
            for k in range(j + 1, n):
                index = ord(s[k]) - ord("a")

                if right_freq[index] == 0:
                    distinct_right += 1

                right_freq[index] += 1

                # Every left substring with this distinct count forms a pair.
                ans += left_counts[distinct_right]

        return ans


if __name__ == "__main__":
    solution = Solution()
    assert solution.countMagicalPairs("aba") == 2
    assert solution.countMagicalPairs("kkk") == 4
    assert solution.countMagicalPairs("abcac") == 7
    print("All sample tests passed.")
