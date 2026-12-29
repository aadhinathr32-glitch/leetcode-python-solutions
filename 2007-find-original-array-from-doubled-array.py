from collections import Counter


class Solution:
    def findOriginalArray(self, changed):
        if len(changed) % 2 != 0:
            return []

        counts = Counter(changed)
        original = []

        # Process smaller values first so each value is paired with its double.
        for num in sorted(changed):
            if counts[num] == 0:
                continue

            doubled = num * 2

            if counts[doubled] == 0:
                return []

            original.append(num)
            counts[num] -= 1
            counts[doubled] -= 1

        return original


if __name__ == "__main__":
    solution = Solution()

    assert solution.findOriginalArray([1, 3, 4, 2, 6, 8]) == [1, 3, 4]
    assert solution.findOriginalArray([6, 3, 0, 1]) == []
    assert solution.findOriginalArray([1]) == []
    assert solution.findOriginalArray([0, 0]) == [0]

    print("All sample tests passed.")
