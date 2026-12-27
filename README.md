# DSA Python Practice 🚀

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Problems Practiced](https://img.shields.io/badge/Practiced-14-brightgreen)
![Platform](https://img.shields.io/badge/Platform-LeetCode%20%7C%20GfG-orange)

Data Structures and Algorithms problems solved in Python while preparing for coding interviews, placements and technical exams. Every solution includes the idea behind it, a brute-force vs. optimised comparison where relevant, and a time/space complexity analysis.

## 📚 Problem Index

| #  | Problem | Topic | Difficulty | Pattern | Time | Space | Solution |
|----|---------|-------|:----------:|---------|------|-------|----------|
| 1  | [Two Sum](https://leetcode.com/problems/two-sum/) | Array, Hash Map | 🟢 Easy | Hash Map (complement lookup) | O(n) | O(n) | [Code](Arrays/001_Two_Sum.py) |
| 15 | [3Sum](https://leetcode.com/problems/3sum/) | Array | 🟡 Medium | Sorting + Two Pointers | O(n²) | O(1)* | [Code](Arrays/015_Three_Sum.py) |
| 16 | [3Sum Closest](https://leetcode.com/problems/3sum-closest/) | Array | 🟡 Medium | Sorting + Two Pointers | O(n²) | O(1)* | [Code](Arrays/016_Three_Sum_Closest.py) |
| 259 | [3Sum Smaller](https://leetcode.com/problems/3sum-smaller/) 🔒 Premium | Array | 🟡 Medium | Sorting + Two Pointers / Counting | O(n²) | O(1)* | [Code](Arrays/259_Three_Sum_Smaller.py) |
| 83 | [Remove Duplicates from Sorted List](https://leetcode.com/problems/remove-duplicates-from-sorted-list/) | Linked List | 🟢 Easy | Single Pointer | O(n) | O(1) | [Code](Linked_List/083_Remove_Duplicates.py) |
| 167 | [Two Sum II](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/) | Array | 🟡 Medium | Two Pointers | O(n) | O(1) | [Code](Arrays/167_Two_Sum_II.py) |
| 283 | [Move Zeroes](https://leetcode.com/problems/move-zeroes/) | Array | 🟢 Easy | Two Pointers | O(n) | O(1) | [Code](Arrays/283_Move_Zeroes.py) |
| 344 | [Reverse String](https://leetcode.com/problems/reverse-string/) | String | 🟢 Easy | Two Pointers | O(n) | O(1) | [Code](Strings/344_Reverse_String.py) |
| 242 | [Valid Anagram](https://leetcode.com/problems/valid-anagram/) | String | 🟢 Easy | Frequency Count | O(n) | O(1) | [Code](Strings/242_Valid_Anagram.py) |
| 151 | [Reverse Words in a String](https://leetcode.com/problems/reverse-words-in-a-string/) | String | 🟡 Medium | Split, Reverse & Join | O(n) | O(n) | [Code](Strings/151_Reverse_Words_in_a_String.py) |
| 387 | [First Unique Character in a String](https://leetcode.com/problems/first-unique-character-in-a-string/) | String | 🟢 Easy | Hash Map / Frequency Count | O(n) | O(1) | [Code](Strings/387_First_Unique_Character.py) |
| 268 | [Missing Number](https://leetcode.com/problems/missing-number/) | Array | 🟢 Easy | Math / Sum | O(n) | O(1) | [Code](Arrays/268_Missing_Number.py) |
| 217 | [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) | Array | 🟢 Easy | Hash Set | O(n) | O(n) | [Code](Arrays/217_Contains_Duplicate.py) |
| GfG | [Maximum Sum Subarray of Size K](https://www.geeksforgeeks.org/problems/max-sum-subarray-of-size-k5313/1) | Array | 🟢 Easy | Fixed-Size Sliding Window | O(n) | O(1) | [Code](Arrays/GFG_Maximum_Sum_Subarray_of_Size_K.py) |


## 🗂️ Repository Structure

```text
DSA-Python-Practice/
├── README.md
├── Arrays/
│   ├── 001_Two_Sum.py
│   ├── 015_Three_Sum.py
│   └── GFG_Maximum_Sum_Subarray_of_Size_K.py
└── Linked_List/
    └── 083_Remove_Duplicates.py
```

Files are named by problem number or platform/problem title and grouped by topic.

## 💡 Featured Solutions

<details>
<summary><b>1. Two Sum</b> (Array, Hash Map)</summary>

**Problem:** Given an array of integers and a target, return the indices of the two numbers that add up to the target.

```text
Input:  nums = [2, 7, 11, 15], target = 9
Output: [0, 1]
```

**Brute force:** check every pair → O(n²) time, O(1) space.

**Optimised:** while scanning, store each number's index in a hash map. For each element, check whether `target - nums[i]` has already been seen → O(n) time, O(n) space.

```python
class Solution:
    def twoSum(self, nums, target):
        seen = {}  # value -> index

        for i, num in enumerate(nums):
            diff = target - num
            if diff in seen:
                return [seen[diff], i]
            seen[num] = i

        return []  # no valid pair
```

**Key takeaway:** trading space for time with a hash map turns a nested loop into a single pass.

</details>

<details>
<summary><b>83. Remove Duplicates from Sorted List</b> (Linked List)</summary>

**Problem:** Given the head of a sorted linked list, delete duplicates so each value appears only once.

```text
Input:  1 → 1 → 2 → 3 → 3
Output: 1 → 2 → 3
```

**Approach:** walk the list with one pointer. If the current node's value equals the next node's, skip the next node; otherwise advance.

```python
class Solution:
    def deleteDuplicates(self, head):
        current = head

        while current and current.next:
            if current.val == current.next.val:
                current.next = current.next.next  # skip the duplicate
            else:
                current = current.next

        return head
```

**Complexity:** O(n) time, O(1) space (in-place).

**Key takeaway:** because the list is sorted, duplicates are always adjacent, so no extra data structure is needed.

</details>

## 🧠 Patterns Learned

- **Fixed-size Sliding Window** – maintain a running sum by subtracting the outgoing element and adding the incoming element (GfG Maximum Sum Subarray of Size K).

- **Hash Map lookup** – replace an inner loop with O(1) membership checks (Two Sum).
- **Single / two pointers** – exploit sorted order and in-place traversal (Remove Duplicates, Two Sum II, Move Zeroes, Reverse String, 3Sum, 3Sum Closest, 3Sum Smaller).
- **Frequency counting** – use a hash map to count characters (Valid Anagram, First Unique Character).
- **String manipulation** – split, reverse and join words (Reverse Words).
- **Math and hashing** – use expected sums and sets (Missing Number, Contains Duplicate).

*(3Sum Smaller is a LeetCode Premium problem; solution practiced locally.)*

## 🎯 Learning Goals

- Strengthen Python fundamentals.
- Recognise common problem-solving patterns.
- Compare brute-force and optimised approaches.
- Get comfortable with time and space complexity analysis.
- Be ready for technical interviews and coding assessments.

## 🗺️ Roadmap

- [x] Arrays & Hash Maps (started)
- [x] Linked Lists (started)
- [ ] Strings
- [x] Sliding Window (started)
- [ ] Two Pointers
- [ ] Stacks & Queues
- [ ] Binary Search
- [ ] Recursion & Backtracking
- [ ] Trees & Graphs
- [ ] Dynamic Programming

## 📈 Progress

| Difficulty | Solved |
|------------|-------:|
| 🟢 Easy    | 9 |
| 🟡 Medium  | 4 |
| 🔴 Hard    | 0 |
| **Total**  | **14** |

## ▶️ Running a Solution

Each file contains a `Solution` class meant for LeetCode. To test locally, import the class and call the method:

```python
from Arrays.001_Two_Sum import Solution  # or copy the class into a scratch file

print(Solution().twoSum([2, 7, 11, 15], 9))  # [0, 1]
```

> Note: Python can't import modules whose names start with a digit using a normal `import`. Use `importlib`, or rename files to start with a letter (e.g. `two_sum_001.py`), or just paste the class into a test file.

## 🛠️ Tech Stack

Python 3 · LeetCode · Git & GitHub

## 👨‍💻 Author

**Abhishek Sontakke**
MCA Student | AI/ML Enthusiast | Python Programmer

[![GitHub](https://img.shields.io/badge/GitHub-abhiii04--25-181717?logo=github)](https://github.com/abhiii04-25)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Abhishek%20Sontakke-0A66C2?logo=linkedin)](https://www.linkedin.com/in/abhishek-sontakke-366550382/)

---

⭐ If this helps your prep, consider starring the repo.

*Learning DSA one problem at a time. Consistency over perfection!*
