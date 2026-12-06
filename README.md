# DSA Python Practice 🚀

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Problems Solved](https://img.shields.io/badge/Solved-2-brightgreen)
![Platform](https://img.shields.io/badge/Platform-LeetCode-orange)

Data Structures and Algorithms problems solved in Python while preparing for coding interviews, placements and technical exams. Every solution includes the idea behind it, a brute-force vs. optimised comparison where relevant, and a time/space complexity analysis.

## 📚 Problem Index

| #  | Problem | Topic | Difficulty | Pattern | Time | Space | Solution |
|----|---------|-------|:----------:|---------|------|-------|----------|
| 1  | [Two Sum](https://leetcode.com/problems/two-sum/) | Array, Hash Map | 🟢 Easy | Hash Map (complement lookup) | O(n) | O(n) | [Code](Arrays/001_Two_Sum.py) |
| 83 | [Remove Duplicates from Sorted List](https://leetcode.com/problems/remove-duplicates-from-sorted-list/) | Linked List | 🟢 Easy | Single Pointer | O(n) | O(1) | [Code](Linked_List/083_Remove_Duplicates.py) |

## 🗂️ Repository Structure

```text
DSA-Python-Practice/
├── README.md
├── Arrays/
│   └── 001_Two_Sum.py
└── Linked_List/
    └── 083_Remove_Duplicates.py
```

Files are named `<LeetCode number>_<Problem_Name>.py` and grouped by topic.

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

- **Hash Map lookup** – replace an inner loop with O(1) membership checks (Two Sum).
- **Single / two pointers** – exploit sorted order to work in place (Remove Duplicates).

*(New patterns get added here as problems are solved.)*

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
- [ ] Two Pointers & Sliding Window
- [ ] Stacks & Queues
- [ ] Binary Search
- [ ] Recursion & Backtracking
- [ ] Trees & Graphs
- [ ] Dynamic Programming

## 📈 Progress

| Difficulty | Solved |
|------------|-------:|
| 🟢 Easy    | 2 |
| 🟡 Medium  | 0 |
| 🔴 Hard    | 0 |
| **Total**  | **2** |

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
