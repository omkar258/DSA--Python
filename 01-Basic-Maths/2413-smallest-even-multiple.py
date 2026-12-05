
"""
LeetCode 2413: Smallest Even Multiple

Difficulty: Easy
Topic: Basic Mathematics

Problem:
https://leetcode.com/problems/smallest-even-multiple/

Approach:
If n is even, return n.
Otherwise, return 2 * n.

Time Complexity: O(1)
Space Complexity: O(1)
"""


class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        if n % 2 == 0:
            return n
        else:
            return 2 * n


if __name__ == "__main__":
    solution = Solution()

    assert solution.smallestEvenMultiple(5) == 10
    assert solution.smallestEvenMultiple(6) == 6
    assert solution.smallestEvenMultiple(1) == 2

    print("All test cases passed!")
