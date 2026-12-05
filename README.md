# DSA--Python
My Data Structures and Algorithms learning journey using Python, including LeetCode solutions, optimized approaches, complexity analysis and technical interview preparation.

<!-- portfolio-sync:start -->
## Imported DSA practice

Python practice examples organized by topic. Assistant-generated snippets are guided learning references, not evidence of independently solved or accepted submissions.

**39 imported implementations** (including alternative versions).

Complexities use conventional unit-cost arithmetic and exclude caller-owned input unless noted. d = digits; u = distinct characters. Syntax checks do not establish correctness.


### 01-Basic-Maths

| Problem | LeetCode | Code | Time | Space | Source | Notes |
|---|---|---|---|---|---|---|
| Armstrong Number | [1134](https://leetcode.com/problems/armstrong-number/) | [Python](Imported/01-Basic-Maths/1134-armstrong-number/solution-4444f43f015a.py) | O(d)* | O(d) | AI-guided reference | Nonnegative input; d digits; exponentiation treated as unit-cost |
| Even or Odd | — | [Python](Imported/01-Basic-Maths/even-or-odd/solution-ea2665b42aa3.py) | O(1) | O(1) | AI-guided reference | Interactive example |
| Fibonacci Sequence | — | [Python](Imported/01-Basic-Maths/fibonacci-sequence/solution-a1e3568f5143.py) | O(n) | O(n) | AI-guided reference | Returns two terms even when n is 0 or 1 |
| Leap Year Check | — | [Python](Imported/01-Basic-Maths/leap-year-check/solution-813ccec2e8cd.py) | O(1) | O(1) | AI-guided reference | Gregorian rule |
| Positive Negative or Zero | — | [Python](Imported/01-Basic-Maths/positive-negative-or-zero/solution-aa7e13d0a211.py) | O(1) | O(1) | AI-guided reference | Interactive example |
| Prime Number Check | — | [Python](Imported/01-Basic-Maths/prime-number-check/solution-7d47aa643f31.py) | O(sqrt(n)) | O(1) | AI-guided reference | 6k plus or minus 1 trial division |
| Prime Number Check | — | [Python](Imported/01-Basic-Maths/prime-number-check/solution-9229cd0bd45d.py) | O(sqrt(n)) | O(1) | AI-guided reference | Alternative presentation of same algorithm |
| Quadratic Equation Roots | — | [Python](Imported/01-Basic-Maths/quadratic-equation-roots/solution-a218d1928ea5.py) | O(1) | O(1) | AI-guided reference | Assumes nonzero leading coefficient |
| Right Triangle Check | — | [Python](Imported/01-Basic-Maths/right-triangle-check/solution-97d4c4af5c35.py) | O(1) | O(1) | AI-guided reference | Does not reject nonpositive sides; exact float comparison |

### 02-Arrays

| Problem | LeetCode | Code | Time | Space | Source | Notes |
|---|---|---|---|---|---|---|
| List Intersection with Duplicates | — | [Python](Imported/02-Arrays/list-intersection-with-duplicates/solution-65687d7ee7dc.py) | O(n*m) | O(n) | AI-guided reference | Preserves duplicates from first list; not exact LeetCode 349 or 350 |
| Maximum Subarray | [53](https://leetcode.com/problems/maximum-subarray/) | [Python](Imported/02-Arrays/0053-maximum-subarray/solution-2bdba0c7c08f.py) | O(n) | O(n) | AI-guided reference | Kadane; slicing creates a copy; nonempty input |
| Move Zeroes | [283](https://leetcode.com/problems/move-zeroes/) | [Python](Imported/02-Arrays/0283-move-zeroes/solution-631fbfbdb46c.py) | O(n) | O(1) | AI-guided reference | Mutates list; returns it rather than None |
| Two Sum | [1](https://leetcode.com/problems/two-sum/) | [Python](Imported/02-Arrays/0001-two-sum/solution-6c1f8f013e63.py) | O(n) | O(n) | AI-guided reference | Hash map |
| Two Sum | [1](https://leetcode.com/problems/two-sum/) | [Python](Imported/02-Arrays/0001-two-sum/solution-b77d034e1ca4.py) | O(n) | O(n) | AI-guided reference | Alternative hash map presentation |

### 03-Strings

| Problem | LeetCode | Code | Time | Space | Source | Notes |
|---|---|---|---|---|---|---|
| First Nonrepeating Character | — | [Python](Imported/03-Strings/first-nonrepeating-character/solution-8d4f058fab0f.py) | O(n) | O(u) | AI-guided reference | Returns character, not index; u distinct characters |
| Valid Palindrome | [125](https://leetcode.com/problems/valid-palindrome/) | [Python](Imported/03-Strings/0125-valid-palindrome/solution-26bc7ec79a51.py) | O(n) | O(n) | AI-guided reference | Normalized string; not integer palindrome |

### 04-Sliding-Window

| Problem | LeetCode | Code | Time | Space | Source | Notes |
|---|---|---|---|---|---|---|
| Longest Substring Without Repeating Characters | [3](https://leetcode.com/problems/longest-substring-without-repeating-characters/) | [Python](Imported/04-Sliding-Window/0003-longest-substring-without-repeating-characters/solution-7467b0f203af.py) | O(n) | O(u) | AI-guided reference | u distinct characters |
| Maximum Fixed Window Sum | — | [Python](Imported/04-Sliding-Window/maximum-fixed-window-sum/solution-0e14d026a6df.py) | O(n) | O(k) | AI-guided reference | Initial slice; assumes 1 &lt;= k &lt;= n |
| Maximum Fixed Window Sum | — | [Python](Imported/04-Sliding-Window/maximum-fixed-window-sum/solution-e946a42493cc.py) | O(n) | O(1) | AI-guided reference | Alternative; assumes 1 &lt;= k &lt;= n |
| Minimum Size Subarray Sum | [209](https://leetcode.com/problems/minimum-size-subarray-sum/) | [Python](Imported/04-Sliding-Window/0209-minimum-size-subarray-sum/solution-09f100557040.py) | O(n) | O(1) | AI-guided reference | Alternative parameter order; positive inputs |
| Minimum Size Subarray Sum | [209](https://leetcode.com/problems/minimum-size-subarray-sum/) | [Python](Imported/04-Sliding-Window/0209-minimum-size-subarray-sum/solution-e78ebd40f20b.py) | O(n) | O(1) | AI-guided reference | Positive inputs and target assumed |

### 05-Linked-Lists

| Problem | LeetCode | Code | Time | Space | Source | Notes |
|---|---|---|---|---|---|---|
| Linked List Cycle | [141](https://leetcode.com/problems/linked-list-cycle/) | [Python](Imported/05-Linked-Lists/0141-linked-list-cycle/solution-aa7464c08e2d.py) | O(n) | O(1) | AI-guided reference | Floyd cycle detection |
| Linked List Deletion | — | [Python](Imported/05-Linked-Lists/linked-list-deletion/solution-18d5171fe509.py) | O(1) | O(1) | AI-guided reference | Delete after given predecessor |
| Linked List Insertion | — | [Python](Imported/05-Linked-Lists/linked-list-insertion/solution-00c87310a912.py) | O(1) | O(1) | AI-guided reference | Requires Node definition in calling environment |
| Linked List Node | — | [Python](Imported/05-Linked-Lists/linked-list-node/solution-c3ca9a4b5c3e.py) | O(1) | O(1) | AI-guided reference | Node definition |
| Linked List Traversal | — | [Python](Imported/05-Linked-Lists/linked-list-traversal/solution-7299898a4eff.py) | O(n) | O(1) | AI-guided reference | Requires compatible node objects |
| Middle of Linked List | [876](https://leetcode.com/problems/middle-of-the-linked-list/) | [Python](Imported/05-Linked-Lists/0876-middle-of-linked-list/solution-484e3ba5f566.py) | O(n) | O(1) | AI-guided reference | Slow and fast pointers |
| Reverse Linked List | [206](https://leetcode.com/problems/reverse-linked-list/) | [Python](Imported/05-Linked-Lists/0206-reverse-linked-list/solution-6b1b90aca245.py) | O(n) | O(1) | AI-guided reference | Iterative pointer reversal |
| Reverse Linked List | [206](https://leetcode.com/problems/reverse-linked-list/) | [Python](Imported/05-Linked-Lists/0206-reverse-linked-list/solution-b082eb836bef.py) | O(n) | O(1) | AI-guided reference | Alternative pointer reversal presentation |
| Reverse Linked List II | [92](https://leetcode.com/problems/reverse-linked-list-ii/) | [Python](Imported/05-Linked-Lists/0092-reverse-linked-list-ii/solution-b5ee49aba101.py) | O(n) | O(1) | AI-guided reference | Requires ListNode definition; valid positions assumed |

### 06-Searching

| Problem | LeetCode | Code | Time | Space | Source | Notes |
|---|---|---|---|---|---|---|
| First Occurrence in Sorted Array | — | [Python](Imported/06-Searching/first-occurrence-in-sorted-array/solution-5c0c55d903c0.py) | O(log n) | O(1) | AI-guided reference | Binary search; not full LeetCode 34 |

### 07-Stacks

| Problem | LeetCode | Code | Time | Space | Source | Notes |
|---|---|---|---|---|---|---|
| Valid Parentheses | [20](https://leetcode.com/problems/valid-parentheses/) | [Python](Imported/07-Stacks/0020-valid-parentheses/solution-9f6a86b745bd.py) | O(n) | O(n) | AI-guided reference | Assumes bracket-only input |

### 08-Prefix-Sum-and-Hashing

| Problem | LeetCode | Code | Time | Space | Source | Notes |
|---|---|---|---|---|---|---|
| Longest Subarray with Sum K | — | [Python](Imported/08-Prefix-Sum-and-Hashing/longest-subarray-with-sum-k/solution-e063b7218336.py) | O(n) | O(n) | AI-guided reference | First prefix index |
| Subarray Sum Equals K | [560](https://leetcode.com/problems/subarray-sum-equals-k/) | [Python](Imported/08-Prefix-Sum-and-Hashing/0560-subarray-sum-equals-k/solution-b716841a2521.py) | O(n) | O(n) | AI-guided reference | Counts subarrays using prefix frequencies |

### 09-Python-Fundamentals

| Problem | LeetCode | Code | Time | Space | Source | Notes |
|---|---|---|---|---|---|---|
| List Operations Demonstration | — | [Python](Imported/09-Python-Fundamentals/list-operations-demonstration/solution-fb4c284f056b.py) | — | — | AI-guided reference | Mixed operations; not a single algorithm |
| Merge Dictionaries | — | [Python](Imported/09-Python-Fundamentals/merge-dictionaries/solution-b14e1b5550c8.py) | O(n) | O(n) | AI-guided reference | n total input entries; later keys override earlier ones |
| Number Square Tuples | — | [Python](Imported/09-Python-Fundamentals/number-square-tuples/solution-5a62cb332430.py) | O(n) | O(n) | AI-guided reference | List comprehension |
| Number Square Tuples | — | [Python](Imported/09-Python-Fundamentals/number-square-tuples/solution-a73a168cc69a.py) | O(n) | O(n) | AI-guided reference | Alternative presentation |

### 10-Sorting

| Problem | LeetCode | Code | Time | Space | Source | Notes |
|---|---|---|---|---|---|---|
| Median of One Array | — | [Python](Imported/10-Sorting/median-of-one-array/solution-dddc0aa837eb.py) | O(n^2) | O(1) | AI-guided reference | Bubble sort mutates input; nonempty array assumed |

LeetCode links identify matching problem concepts, not submission status. Some examples require input or judge-provided node classes. No imported code is automatically executed.
<!-- portfolio-sync:end -->
