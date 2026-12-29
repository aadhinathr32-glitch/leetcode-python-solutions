class Solution:
    def findReplaceString(self, s, indices, sources, targets):
        # Sort operations by their positions in the original string.
        operations = sorted(zip(indices, sources, targets))

        result = []
        i = 0

        for index, source, target in operations:
            # Apply only when the source matches the original string.
            if s[index:index + len(source)] == source:
                result.append(s[i:index])
                result.append(target)
                i = index + len(source)

        # Keep everything after the final successful replacement.
        result.append(s[i:])
        return "".join(result)


if __name__ == "__main__":
    solution = Solution()

    assert solution.findReplaceString(
        "abcd", [0, 2], ["a", "cd"], ["eee", "ffff"]
    ) == "eeebffff"

    assert solution.findReplaceString(
        "abcd", [0, 2], ["ab", "ec"], ["eee", "ffff"]
    ) == "eeecd"

    print("All sample tests passed.")
