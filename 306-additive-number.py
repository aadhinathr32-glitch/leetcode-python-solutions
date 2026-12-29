class Solution:
    def isAdditiveNumber(self, num: str) -> bool:
        n = len(num)

        def add_strings(a: str, b: str) -> str:
            # Add digit strings directly to avoid integer overflow.
            i, j = len(a) - 1, len(b) - 1
            carry = 0
            result = []

            while i >= 0 or j >= 0 or carry:
                total = carry

                if i >= 0:
                    total += int(a[i])
                    i -= 1

                if j >= 0:
                    total += int(b[j])
                    j -= 1

                result.append(str(total % 10))
                carry = total // 10

            return "".join(reversed(result))

        # Try every possible pair of first and second numbers.
        for first_end in range(1, n):
            first = num[:first_end]

            # A number longer than one digit cannot start with zero.
            if len(first) > 1 and first[0] == "0":
                break

            for second_end in range(first_end + 1, n):
                second = num[first_end:second_end]

                if len(second) > 1 and second[0] == "0":
                    break

                a, b = first, second
                index = second_end
                count = 2

                while index < n:
                    total = add_strings(a, b)

                    if not num.startswith(total, index):
                        break

                    index += len(total)
                    a, b = b, total
                    count += 1

                if index == n and count >= 3:
                    return True

        return False


if __name__ == "__main__":
    solution = Solution()
    assert solution.isAdditiveNumber("112358") is True
    assert solution.isAdditiveNumber("199100199") is True
    assert solution.isAdditiveNumber("1023") is False
    assert solution.isAdditiveNumber("000") is True
    assert solution.isAdditiveNumber("0123") is False
    print("All sample tests passed.")
