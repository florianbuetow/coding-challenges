# Coding Challenges

This repository contains a collection of coding problems solved on various platforms, like LeetCode, Deep-ML, Codewars, and Advent of Code, organized by difficulty or type. Each solution is implemented in Python and includes a breakdown of the time complexity and space complexity. The goal of this repository is to document problem-solving techniques, data structures, and algorithms while providing insights into the performance of each approach.

![Solutions Growth](solutions_growth.png)

## Directory Structure

```
.
├── aoc/               # Advent of Code problems
│   └── {year}/        # Year (e.g., 2025)
│       └── day-{XX}/  # Day folder with solutions
├── codewars/          # Codewars problems
│   └── kyu-{N}/       # Kyu level (e.g., kyu-4)
├── deep-ml/           # Deep-ML problems
│   ├── easy/          # Easy difficulty problems
│   └── medium/        # Medium difficulty problems
├── hackerrank/        # HackerRank problems
│   ├── easy/          # Easy difficulty problems
│   └── medium/        # Medium difficulty problems
├── leetcode/          # LeetCode problems
│   ├── easy/          # Easy difficulty problems
│   ├── medium/        # Medium difficulty problems
│   └── hard/          # Hard difficulty problems
├── generate_readme.py # README generator script
├── DESCRIPTION.md     # Project description
├── USAGE.md           # Usage instructions
└── justfile           # Build automation
```

## Stats

| Category | Solves | LOC | Avg LOC | def | lambda | if | for | while | break | continue | return | list | set | dict | heapq | deque | sort | bisect |
|----------|--------|-----|---------|-----|--------|----|----|-------|-------|----------|--------|------|-----|------|-------|-------|------|--------|
| aoc-2025 | 24 | 1209 | 50 | 88 | 1 | 125 | 140 | 6 | 1 | 10 | 85 | 4 | 10 | 15 | 2 | 5 | 3 | 0 |
| codewars-kyu-4 | 1 | 55 | 55 | 2 | 0 | 6 | 7 | 0 | 0 | 3 | 2 | 4 | 1 | 1 | 0 | 0 | 0 | 0 |
| codewars-kyu-5 | 1 | 19 | 19 | 2 | 0 | 2 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| deep-ml-easy | 9 | 72 | 8 | 10 | 0 | 2 | 13 | 0 | 0 | 0 | 12 | 3 | 0 | 0 | 0 | 0 | 0 | 0 |
| deep-ml-medium | 5 | 69 | 13 | 5 | 0 | 1 | 7 | 0 | 0 | 0 | 8 | 2 | 0 | 0 | 0 | 0 | 0 | 0 |
| hackerrank-easy | 2 | 17 | 8 | 2 | 0 | 4 | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| hackerrank-medium | 3 | 57 | 19 | 4 | 1 | 3 | 7 | 0 | 0 | 0 | 6 | 0 | 0 | 2 | 0 | 0 | 1 | 0 |
| leetcode-easy | 142 | 2309 | 16 | 194 | 6 | 187 | 178 | 54 | 6 | 17 | 233 | 4 | 7 | 16 | 1 | 0 | 16 | 0 |
| leetcode-medium | 219 | 5526 | 25 | 382 | 9 | 561 | 420 | 124 | 22 | 58 | 467 | 7 | 44 | 68 | 12 | 31 | 33 | 7 |
| leetcode-hard | 37 | 1164 | 31 | 67 | 5 | 109 | 99 | 24 | 11 | 17 | 84 | 3 | 7 | 15 | 8 | 5 | 9 | 9 |
| **total** | 443 | 10497 | 23 | 756 | 22 | 1000 | 873 | 208 | 40 | 105 | 901 | 27 | 69 | 117 | 23 | 41 | 62 | 16 |

---

## Recent Solves

| Date | Type | Challenge | Problem | Solution |
| --- | --- | --- | --- | --- |
| 2026-12-05 | LeetCode Medium | Resulting String After Adjacent Removals | [leetcode.com](https://leetcode.com/problems/resulting-string-after-adjacent-removals/) | [python](leetcode/medium/3561.%20Resulting%20String%20After%20Adjacent%20Removals.py) |
| 2026-12-04 | LeetCode Easy | First Matching Character From Both Ends | [leetcode.com](https://leetcode.com/problems/first-matching-character-from-both-ends/) | [python](leetcode/easy/3884.%20First%20Matching%20Character%20From%20Both%20Ends.py) |
| 2026-11-18 | LeetCode Medium | Minimum Number of Changes to Make Binary String Beautiful | [leetcode.com](https://leetcode.com/problems/minimum-number-of-changes-to-make-binary-string-beautiful/) | [python](leetcode/medium/2914.%20Minimum%20Number%20of%20Changes%20to%20Make%20Binary%20String%20Beautiful.py) |
| 2026-11-16 | LeetCode Easy | Calculate Digit Sum of a String | [leetcode.com](https://leetcode.com/problems/calculate-digit-sum-of-a-string/) | [python](leetcode/easy/2243.%20Calculate%20Digit%20Sum%20of%20a%20String.py) |
| 2026-11-15 | LeetCode Medium | Number of Sub-arrays With Odd Sum | [leetcode.com](https://leetcode.com/problems/number-of-sub-arrays-with-odd-sum/) | [python](leetcode/medium/1524.%20Number%20of%20Sub-arrays%20With%20Odd%20Sum.py) |
| 2026-11-14 | LeetCode Easy | Minimum Positive Sum Subarray | [leetcode.com](https://leetcode.com/problems/minimum-positive-sum-subarray/) | [python](leetcode/easy/3364.%20Minimum%20Positive%20Sum%20Subarray.py) |
| 2026-11-14 | LeetCode Easy | Minimum Positive Sum Subarray | [leetcode.com](https://leetcode.com/problems/minimum-positive-sum-subarray/) | [python](leetcode/easy/3364.%20Minimum%20Positive%20Sum%20Subarray.py) |
| 2026-11-08 | LeetCode Medium | Count Servers that Communicate | [leetcode.com](https://leetcode.com/problems/count-servers-that-communicate/) | [python](leetcode/medium/1267.%20Count%20Servers%20that%20Communicate.py) |
| 2026-11-07 | LeetCode Medium | Minimum Moves to Equal Array Elements II | [leetcode.com](https://leetcode.com/problems/minimum-moves-to-equal-array-elements-ii/) | [python](leetcode/medium/462.%20Minimum%20Moves%20to%20Equal%20Array%20Elements%20II.py) |
| 2026-11-07 | LeetCode Medium | Count Islands With Total Value Divisible by K | [leetcode.com](https://leetcode.com/problems/count-islands-with-total-value-divisible-by-k) | [python](leetcode/medium/3619.%20Count%20Islands%20With%20Total%20Value%20Divisible%20by%20K.py) |
# Advent of Code
### 2025
| Day | Challenge | Time | Space | Problem | Solution |
| --- | --- | --- | --- | --- | --- |
| 1 | Secret Entrance 1/2 | O(n) | O(1) | [adventofcode.com](https://adventofcode.com/2025/day/1) | [python](aoc/2025/day-01/solution_part_1.py) |
| 1 | Secret Entrance 2/2 | O(n) | O(1) | [adventofcode.com](https://adventofcode.com/2025/day/1) | [python](aoc/2025/day-01/solution_part_2.py) |
| 2 | Gift Shop 1/2 | N/A | O(n) | [adventofcode.com](https://adventofcode.com/2025/day/2) | [python](aoc/2025/day-02/solution_part_1.py) |
| 2 | Gift Shop 2/2 | N/A | O(n) | [adventofcode.com](https://adventofcode.com/2025/day/2) | [python](aoc/2025/day-02/solution_part_2.py) |
| 3 | Lobby 1/2 | O(n*m) | O(n) | [adventofcode.com](https://adventofcode.com/2025/day/3) | [python](aoc/2025/day-03/solution_part_1.py) |
| 3 | Lobby 2/2 | O(n*m) | O(n) | [adventofcode.com](https://adventofcode.com/2025/day/3) | [python](aoc/2025/day-03/solution_part_2.py) |
| 4 | Printing Department 1/2 | N/A | O(n*m) | [adventofcode.com](https://adventofcode.com/2025/day/4) | [python](aoc/2025/day-04/solution_part_1.py) |
| 4 | Printing Department 2/2 | N/A | O(n*m) | [adventofcode.com](https://adventofcode.com/2025/day/4) | [python](aoc/2025/day-04/solution_part_2.py) |
| 5 | Cafeteria 1/2 | O(n log n) | O(n) | [adventofcode.com](https://adventofcode.com/2025/day/5) | [python](aoc/2025/day-05/solution_part_1.py) |
| 5 | Cafeteria 2/2 | O(n log n) | O(n) | [adventofcode.com](https://adventofcode.com/2025/day/5) | [python](aoc/2025/day-05/solution_part_2.py) |
| 6 | Trash Compactor 1/2 | O(n*m) | O(m) | [adventofcode.com](https://adventofcode.com/2025/day/6) | [python](aoc/2025/day-06/solution_part_1.py) |
| 6 | Trash Compactor 2/2 | O(n*m) | O(n*m) | [adventofcode.com](https://adventofcode.com/2025/day/6) | [python](aoc/2025/day-06/solution_part_2.py) |
| 7 | Laboratories 1/2 | O(n*m) | O(m) | [adventofcode.com](https://adventofcode.com/2025/day/7) | [python](aoc/2025/day-07/solution_part_1.py) |
| 7 | Laboratories 2/2 | O(n*m) | O(m) | [adventofcode.com](https://adventofcode.com/2025/day/7) | [python](aoc/2025/day-07/solution_part_2.py) |
| 8 | Playground 1/2 | O(n*n) | O(n) | [adventofcode.com](https://adventofcode.com/2025/day/8) | [python](aoc/2025/day-08/solution_part_1.py) |
| 8 | Playground 2/2 | O(n*n) | O(n) | [adventofcode.com](https://adventofcode.com/2025/day/8) | [python](aoc/2025/day-08/solution_part_2.py) |
| 9 | Movie Theater 1/2 | O(n*n) | O(n) | [adventofcode.com](https://adventofcode.com/2025/day/9) | [python](aoc/2025/day-09/solution_part_1.py) |
| 9 | Movie Theater 2/2 | O(n^4) | O(n^2) | [adventofcode.com](https://adventofcode.com/2025/day/9) | [python](aoc/2025/day-09/solution_part_2.py) |
| 10 | Factory 1/2 | O(n*m) | O(m) | [adventofcode.com](https://adventofcode.com/2025/day/10) | [python](aoc/2025/day-10/solution_part_1.py) |
| 10 | Factory 2/2 | O(n*m) | O(m) | [adventofcode.com](https://adventofcode.com/2025/day/10) | [python](aoc/2025/day-10/solution_part_2.py) |
| 11 | Reactor 1/2 | O(n*m) | O(m) | [adventofcode.com](https://adventofcode.com/2025/day/11) | [python](aoc/2025/day-11/solution_part_1.py) |
| 11 | Reactor 2/2 | O(n*m) | O(n*m) | [adventofcode.com](https://adventofcode.com/2025/day/11) | [python](aoc/2025/day-11/solution_part_2.py) |
| 12 | Christmas Tree Farm 1/2 | O(m * k^k) | O(n + k) | [adventofcode.com](https://adventofcode.com/2025/day/12) | [python](aoc/2025/day-12/solution_part_1.py) |
| 12 | Christmas Tree Farm 2/2 | O(1) | O(1) | [adventofcode.com](https://adventofcode.com/2025/day/12) | [python](aoc/2025/day-12/solution_part_2.py) |

# Codewars
### Kyu-4
| Challenge | Time | Space | Problem | Solution |
| --- | --- | --- | --- | --- |
| The Observed Pin | O(n) | O(n) | [codewars.com](https://www.codewars.com/kata/5263c6999e0f40dee200059d) | [python](codewars/kyu-4/the_observed_pin.py) |

### Kyu-5
| Challenge | Time | Space | Problem | Solution |
| --- | --- | --- | --- | --- |
| Rot13 | O(n) | O(n) | [codewars.com](https://www.codewars.com/kata/530e15517bc88ac656000716/) | [python](codewars/kyu-5/rot13.py) |

# Deep-ml
### Easy
| Nr. | Challenge | Time | Space | Problem | Solution |
| --- | --- | --- | --- | --- | --- |
| 1 | Matrix times Vector | O(n*m) | O(m) | [deep-ml.com](https://www.deep-ml.com/problem/Matrix%20times%20Vector) | [python](deep-ml/easy/1%20Matrix%20times%20Vector.py) |
| 2 | Transpose of a Matrix | O(width * height) | O(width * height) | N/A | [python](deep-ml/easy/2%20Transpose%20of%20a%20Matrix.py) |
| 3 | Reshape Matrix | N/A | N/A | N/A | [python](deep-ml/easy/3%20Reshape%20Matrix.py) |
| 4 | Calculate Mean by Row or Column | N/A | N/A | N/A | [python](deep-ml/easy/4%20Calculate%20Mean%20by%20Row%20or%20Column.py) |
| 5 | Scalar Multiplication of a Matrix | N/A | N/A | N/A | [python](deep-ml/easy/5%20Scalar%20Multiplication%20of%20a%20Matrix.py) |
| 9 | Sigmoid Activation Function Understanding | N/A | N/A | N/A | [python](deep-ml/easy/Sigmoid%20Activation%20Function%20Understanding.py) |
| 16 | Feature Scaling Implementation | N/A | N/A | N/A | [python](deep-ml/easy/16%20Feature%20Scaling%20Implementation.py) |
| 23 | Softmax Activation Function Implementation | N/A | N/A | N/A | [python](deep-ml/easy/23%20Softmax%20Activation%20Function%20Implementation.py) |
| 24 | Single Neuron | N/A | N/A | N/A | [python](deep-ml/easy/24%20Single%20Neuron.py) |

### Medium
| Nr. | Challenge | Time | Space | Problem | Solution |
| --- | --- | --- | --- | --- | --- |
| 4 | Calculate 2x2 Matrix Inverse | N/A | N/A | N/A | [python](deep-ml/medium/Calculate%202x2%20Matrix%20Inverse.py) |
| 5 | Calculate Covariance Matrix | N/A | N/A | N/A | [python](deep-ml/medium/Calculate%20Covariance%20Matrix.py) |
| 9 | Matrix times Matrix | O(n^3) | O(n^2) | N/A | [python](deep-ml/medium/9%20Matrix%20times%20Matrix.py) |
| 11 | Solve Linear Equations using Jacobi Method | N/A | N/A | N/A | [python](deep-ml/medium/11%20Solve%20Linear%20Equations%20using%20Jacobi%20Method.py) |
| 18 | Cross-Validation Data Split Implementation | N/A | N/A | N/A | [python](deep-ml/medium/18%20Cross-Validation%20Data%20Split%20Implementation.py) |

# Hackerrank
### Easy
| Nr. | Challenge | Time | Space | Problem | Solution |
| --- | --- | --- | --- | --- | --- |
| 1 | compare-the-triplets | O(1) | O(1) | [hackerrank.com](https://www.hackerrank.com/challenges/compare-the-triplets) | [python](hackerrank/easy/compare-the-triplets.py) |
| 2 | time-conversion | O(1) | O(1) | [hackerrank.com](https://www.hackerrank.com/challenges/time-conversion) | [python](hackerrank/easy/time-conversion.py) |

### Medium
| Nr. | Challenge | Time | Space | Problem | Solution |
| --- | --- | --- | --- | --- | --- |
| 1 | gridland-metro | O(n*m + (m+n)log(m+n)) | O(n*m + (m+n)log(m+n)) | [hackerrank.com](https://www.hackerrank.com/challenges/gridland-metro) | [python](hackerrank/medium/gridland-metro.py) |
| 2 | sherlock-and-anagrams | O(n*n) | O(n*n) | [hackerrank.com](https://www.hackerrank.com/challenges/sherlock-and-anagrams) | [python](hackerrank/medium/sherlock-and-anagrams.py) |
| 3 | the-power-sum | O(2^n) | O(n) | [hackerrank.com](https://www.hackerrank.com/challenges/the-power-sum) | [python](hackerrank/medium/the-power-sum.py) |

# Leetcode
### Easy
| Nr. | Challenge | Time | Space | Problem | Solution |
| --- | --- | --- | --- | --- | --- |
| 21 | Merge Two Sorted Lists | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/merge-two-sorted-lists/) | [python](leetcode/easy/21.%20Merge%20Two%20Sorted%20Lists.py) |
| 66 | Plus One | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/plus-one/) | [python](leetcode/easy/66.%20Plus%20One.py) |
| 67 | Add Binary | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/add-binary/) | [python](leetcode/easy/67.%20Add%20Binary.py) |
| 110 | Balanced Binary Tree | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/balanced-binary-tree/) | [python](leetcode/easy/110.%20Balanced%20Binary%20Tree.py) |
| 118 | Pascal's Triangle | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/pascals-triangle) | [python](leetcode/easy/118.%20Pascal%27s%20Triangle.py) |
| 119 | Pascal's Triangle II | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/pascals-triangle-ii/) | [python](leetcode/easy/119.%20Pascal%27s%20Triangle%20II.py) |
| 190 | Reverse Bits | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/reverse-bits/) | [python](leetcode/easy/190.%20Reverse%20Bits.py) |
| 219 | Contains Duplicate II | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/contains-duplicate-ii/) | [python](leetcode/easy/219.%20Contains%20Duplicate%20II.py) |
| 234 | Palindrome Linked List | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/palindrome-linked-list/) | [python](leetcode/easy/234.%20Palindrome%20Linked%20List.py) |
| 401 | Binary Watch | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/binary-watch/) | [python](leetcode/easy/401.%20Binary%20Watch.py) |
| 404 | Sum of Left Leaves | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/sum-of-left-leaves/) | [python](leetcode/easy/404.%20Sum%20of%20Left%20Leaves.py) |
| 459 | Repeated Substring Pattern | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/repeated-substring-pattern/) | [python](leetcode/easy/459.%20Repeated%20Substring%20Pattern.py) |
| 463 | Island Perimeter | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/island-perimeter/) | [python](leetcode/easy/463.%20Island%20Perimeter.py) |
| 482 | License Key Formatting | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/license-key-formatting/) | [python](leetcode/easy/482.%20License%20Key%20Formatting.py) |
| 520 | Detect Capital | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/detect-capital/) | [python](leetcode/easy/520.%20Detect%20Capital.py) |
| 628 | Maximum Product of Three Numbers | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-product-of-three-numbers/) | [python](leetcode/easy/628.%20Maximum%20Product%20of%20Three%20Numbers.py) |
| 657 | Robot Return to Origin | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/robot-return-to-origin/) | [python](leetcode/easy/657.%20Robot%20Return%20to%20Origin.py) |
| 693 | Binary Number with Alternating Bits | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/binary-number-with-alternating-bits/) | [python](leetcode/easy/693.%20Binary%20Number%20with%20Alternating%20Bits.py) |
| 696 | Count Binary Substrings | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/count-binary-substrings/) | [python](leetcode/easy/696.%20Count%20Binary%20Substrings.py) |
| 704 | Binary Search | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/binary-search/) | [python](leetcode/easy/704.%20Binary%20Search.py) |
| 717 | 1-bit and 2-bit Characters | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/bit-and-2-bit-characters/) | [python](leetcode/easy/717.%201-bit%20and%202-bit%20Characters.py) |
| 762 | Prime Number of Set Bits in Binary Representation | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/prime-number-of-set-bits-in-binary-representation/) | [python](leetcode/easy/762.%20Prime%20Number%20of%20Set%20Bits%20in%20Binary%20Representation.py) |
| 796 | Rotate String | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/rotate-string/) | [python](leetcode/easy/796.%20Rotate%20String.py) |
| 812 | Largest Triangle Area | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/largest-triangle-area/) | [python](leetcode/easy/812.%20Largest%20Triangle%20Area.py) |
| 868 | Binary Gap | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/binary-gap/) | [python](leetcode/easy/868.%20Binary%20Gap.py) |
| 876 | Middle of the Linked List | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/middle-of-the-linked-list/) | [python](leetcode/easy/876.%20Middle%20of%20the%20Linked%20List.py) |
| 944 | Delete Columns to Make Sorted | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/delete-columns-to-make-sorted/) | [python](leetcode/easy/944.%20Delete%20Columns%20to%20Make%20Sorted.py) |
| 961 | N-Repeated Element in Size 2N Array | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/n-repeated-element-in-size-2n-array/) | [python](leetcode/easy/961.%20N-Repeated%20Element%20in%20Size%202N%20Array.py) |
| 976 | Largest Perimeter Triangle | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/largest-perimeter-triangle/) | [python](leetcode/easy/976.%20Largest%20Perimeter%20Triangle.py) |
| 1002 | Find Common Characters | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/find-common-characters/) | [python](leetcode/easy/1002.%20Find%20Common%20Characters.py) |
| 1009 | Complement of Base 10 Integer | O(log n) | O(log n) | [leetcode.com](https://leetcode.com/problems/complement-of-base-10-integer/) | [python](leetcode/easy/1009.%20Complement%20of%20Base%2010%20Integer.py) |
| 1018 | Binary Prefix Divisible By 5 | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/binary-prefix-divisible-by-5/) | [python](leetcode/easy/1018.%20Binary%20Prefix%20Divisible%20By%205.py) |
| 1022 | Sum of Root To Leaf Binary Numbers | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/sum-of-root-to-leaf-binary-numbers/) | [python](leetcode/easy/1022.%20Sum%20of%20Root%20To%20Leaf%20Binary%20Numbers.py) |
| 1046 | Last Stone Weight | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/last-stone-weight/) | [python](leetcode/easy/1046.%20Last%20Stone%20Weight.py) |
| 1133 | Largest Unique Number | O(n log n) | O(1) | [leetcode.com](https://leetcode.com/problems/largest-unique-number/) | [python](leetcode/easy/1133.%20Largest%20Unique%20Number.py) |
| 1137 | N-th Tribonacci Number | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/n-th-tribonacci-number/) | [python](leetcode/easy/1137.%20N-th%20Tribonacci%20Number.py) |
| 1200 | Minimum Absolute Difference | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-absolute-difference/) | [python](leetcode/easy/1200.%20Minimum%20Absolute%20Difference.py) |
| 1260 | Shift 2D Grid | O(n * m) | O(n * m) | [leetcode.com](https://leetcode.com/problems/shift-2d-grid/) | [python](leetcode/easy/1260.%20Shift%202D%20Grid.py) |
| 1266 | Minimum Time Visiting All Points | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-time-visiting-all-points/) | [python](leetcode/easy/1266.%20Minimum%20Time%20Visiting%20All%20Points.py) |
| 1304 | Find N Unique Integers Sum up to Zero | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/find-n-unique-integers-sum-up-to-zero/) | [python](leetcode/easy/1304.%20Find%20N%20Unique%20Integers%20Sum%20up%20to%20Zero.py) |
| 1317 | Convert Integer to the Sum of Two No-Zero Integers | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/convert-integer-to-the-sum-of-two-no-zero-integers/) | [python](leetcode/easy/1317.%20Convert%20Integer%20to%20the%20Sum%20of%20Two%20No-Zero%20Integers.py) |
| 1331 | Rank Transform of an Array | O(n log n) | O(n) | [leetcode.com](https://leetcode.com/problems/rank-transform-of-an-array/) | [python](leetcode/easy/1331.%20Rank%20Transform%20of%20an%20Array.py) |
| 1351 | Count Negative Numbers in a Sorted Matrix | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/count-negative-numbers-in-a-sorted-matrix) | [python](leetcode/easy/1351.%20Count%20Negative%20Numbers%20in%20a%20Sorted%20Matrix.py) |
| 1356 | Sort Integers by The Number of 1 Bits | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/sort-integers-by-the-number-of-1-bits) | [python](leetcode/easy/1356.%20Sort%20Integers%20by%20The%20Number%20of%201%20Bits.py) |
| 1380 | Lucky Numbers in a Matrix | O(m * m * n) | O(1) | [leetcode.com](https://leetcode.com/problems/lucky-numbers-in-a-matrix/) | [python](leetcode/easy/1380.%20Lucky%20Numbers%20in%20a%20Matrix.py) |
| 1437 | Check If All 1's Are at Least Length K Places Away | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/check-if-all-1-s-are-at-least-length-k-places-away/) | [python](leetcode/easy/1437.%20Check%20If%20All%201%27s%20Are%20at%20Least%20Length%20K%20Places%20Away.py) |
| 1464 | Maximum Product of Two Elements in an Array | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array/) | [python](leetcode/easy/1464.%20Maximum%20Product%20of%20Two%20Elements%20in%20an%20Array.py) |
| 1469 | Find All The Lonely Nodes | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/find-all-the-lonely-nodes/) | [python](leetcode/easy/1469.%20Find%20All%20The%20Lonely%20Nodes.py) |
| 1518 | Water Bottles (alt) | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/water-bottles/) | [python](leetcode/easy/1518.%20Water%20Bottles%20%28alt%29.py) |
| 1518 | Water Bottles | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/water-bottles/) | [python](leetcode/easy/1518.%20Water%20Bottles.py) |
| 1523 | Count Odd Numbers in an Interval Range | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/count-odd-numbers-in-an-interval-range/) | [python](leetcode/easy/1523.%20Count%20Odd%20Numbers%20in%20an%20Interval%20Range.py) |
| 1582 | Special Positions in a Binary Matrix | O(n * n) | O(n) | [leetcode.com](https://leetcode.com/problems/special-positions-in-a-binary-matrix/) | [python](leetcode/easy/1582.%20Special%20Positions%20in%20a%20Binary%20Matrix.py) |
| 1598 | Crawler Log Folder | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/crawler-log-folder/) | [python](leetcode/easy/1598.%20Crawler%20Log%20Folder.py) |
| 1608 | Special Array With X Elements Greater Than or Equal X | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/special-array-with-x-elements-greater-than-or-equal-x/) | [python](leetcode/easy/1608.%20Special%20Array%20With%20X%20Elements%20Greater%20Than%20or%20Equal%20X.py) |
| 1716 | Calculate Money in Leetcode Bank | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/calculate-money-in-leetcode-bank/) | [python](leetcode/easy/1716.%20Calculate%20Money%20in%20Leetcode%20Bank.py) |
| 1732 | Find the Highest Altitude | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/find-the-highest-altitude/) | [python](leetcode/easy/1732.%20Find%20the%20Highest%20Altitude.py) |
| 1752 | Check if Array Is Sorted and Rotated | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/check-if-array-is-sorted-and-rotated/) | [python](leetcode/easy/1752.%20Check%20if%20Array%20Is%20Sorted%20and%20Rotated.py) |
| 1758 | Minimum Changes To Make Alternating Binary String | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-changes-to-make-alternating-binary-string/) | [python](leetcode/easy/1758.%20Minimum%20Changes%20To%20Make%20Alternating%20Binary%20String.py) |
| 1784 | Check if Binary String Has at Most One Segment of Ones | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/check-if-binary-string-has-at-most-one-segment-of-ones/) | [python](leetcode/easy/1784.%20Check%20if%20Binary%20String%20Has%20at%20Most%20One%20Segment%20of%20Ones.py) |
| 1791 | Find Center of Star Graph | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/find-center-of-star-graph/) | [python](leetcode/easy/1791.%20Find%20Center%20of%20Star%20Graph.py) |
| 1848 | Minimum Distance to the Target Element | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-distance-to-the-target-element/) | [python](leetcode/easy/1848.%20Minimum%20Distance%20to%20the%20Target%20Element.py) |
| 1863 | Sum of All Subset XOR Totals | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/sum-of-all-subset-xor-totals/) | [python](leetcode/easy/1863.%20Sum%20of%20All%20Subset%20XOR%20Totals.py) |
| 1886 | Determine Whether Matrix Can Be Obtained By Rotation | O(n*n) | O(n*n) | [leetcode.com](https://leetcode.com/problems/determine-whether-matrix-can-be-obtained-by-rotation/) | [python](leetcode/easy/1886.%20Determine%20Whether%20Matrix%20Can%20Be%20Obtained%20By%20Rotation.py) |
| 1925 | Count Square Sum Triples | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/count-square-sum-triples/) | [python](leetcode/easy/1925.%20Count%20Square%20Sum%20Triples.py) |
| 1935 | Maximum Number of Words You Can Type (alt) | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-number-of-words-you-can-type/) | [python](leetcode/easy/1935.%20Maximum%20Number%20of%20Words%20You%20Can%20Type%20%28alt%29.py) |
| 1935 | Maximum Number of Words You Can Type | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-number-of-words-you-can-type/) | [python](leetcode/easy/1935.%20Maximum%20Number%20of%20Words%20You%20Can%20Type.py) |
| 1957 | Delete Characters to Make Fancy String | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/delete-characters-to-make-fancy-string/) | [python](leetcode/easy/1957.%20Delete%20Characters%20to%20Make%20Fancy%20String.py) |
| 1967 | Number of Strings That Appear as Substrings in Word | O(n*m) | O(1) | [leetcode.com](https://leetcode.com/problems/number-of-strings-that-appear-as-substrings-in-word/) | [python](leetcode/easy/1967.%20Number%20of%20Strings%20That%20Appear%20as%20Substrings%20in%20Word.py) |
| 1979 | Find Greatest Common Divisor of Array | O(log n) | O(1) | [leetcode.com](https://leetcode.com/problems/find-greatest-common-divisor-of-array/) | [python](leetcode/easy/1979.%20Find%20Greatest%20Common%20Divisor%20of%20Array.py) |
| 2011 | Final Value of Variable After Performing Operations | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/final-value-of-variable-after-performing-operations/) | [python](leetcode/easy/2011.%20Final%20Value%20of%20Variable%20After%20Performing%20Operations.py) |
| 2073 | Time Needed to Buy Tickets | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/time-needed-to-buy-tickets/) | [python](leetcode/easy/2073.%20Time%20Needed%20to%20Buy%20Tickets.py) |
| 2078 | Two Furthest Houses With Different Colors | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/two-furthest-houses-with-different-colors/) | [python](leetcode/easy/2078.%20Two%20Furthest%20Houses%20With%20Different%20Colors.py) |
| 2144 | Minimum Cost of Buying Candies With Discount | O(n log n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-cost-of-buying-candies-with-discount/) | [python](leetcode/easy/2144.%20Minimum%20Cost%20of%20Buying%20Candies%20With%20Discount.py) |
| 2154 | Keep Multiplying Found Values by Two | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/keep-multiplying-found-values-by-two/) | [python](leetcode/easy/2154.%20Keep%20Multiplying%20Found%20Values%20by%20Two.py) |
| 2243 | Calculate Digit Sum of a String | O(n log n) | O(n) | [leetcode.com](https://leetcode.com/problems/calculate-digit-sum-of-a-string/) | [python](leetcode/easy/2243.%20Calculate%20Digit%20Sum%20of%20a%20String.py) |
| 2273 | Find Resultant Array After Removing Anagrams | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/find-resultant-array-after-removing-anagrams/) | [python](leetcode/easy/2273.%20Find%20Resultant%20Array%20After%20Removing%20Anagrams.py) |
| 2331 | Evaluate Boolean Binary Tree | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/evaluate-boolean-binary-tree/) | [python](leetcode/easy/2331.%20Evaluate%20Boolean%20Binary%20Tree.py) |
| 2490 | Circular Sentence | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/circular-sentence/) | [python](leetcode/easy/2490.%20Circular%20Sentence.py) |
| 2515 | Shortest Distance to Target String in a Circular Array | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/shortest-distance-to-target-string-in-a-circular-array/) | [python](leetcode/easy/2515.%20Shortest%20Distance%20to%20Target%20String%20in%20a%20Circular%20Array.py) |
| 2540 | Minimum Common Value | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-common-value/) | [python](leetcode/easy/2540.%20Minimum%20Common%20Value.py) |
| 2574 | Left and Right Sum Differences | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/left-and-right-sum-differences/) | [python](leetcode/easy/2574.%20Left%20and%20Right%20Sum%20Differences.py) |
| 2696 | Minimum String Length After Removing Substrings | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-string-length-after-removing-substrings/) | [python](leetcode/easy/2696.%20Minimum%20String%20Length%20After%20Removing%20Substrings.py) |
| 2784 | Check if Array is Good | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/check-if-array-is-good/) | [python](leetcode/easy/2784.%20Check%20if%20Array%20is%20Good.py) |
| 2833 | Furthest Point From Origin | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/furthest-point-from-origin/) | [python](leetcode/easy/2833.%20Furthest%20Point%20From%20Origin.py) |
| 2946 | Matrix Similarity After Cyclic Shifts | O(n*m) | O(m) | [leetcode.com](https://leetcode.com/problems/matrix-similarity-after-cyclic-shifts/) | [python](leetcode/easy/2946.%20Matrix%20Similarity%20After%20Cyclic%20Shifts.py) |
| 3005 | Count Elements With Maximum Frequency | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/count-elements-with-maximum-frequency/) | [python](leetcode/easy/3005.%20Count%20Elements%20With%20Maximum%20Frequency.py) |
| 3014 | Minimum Number of Pushes to Type Word I | O(n log n) | O(n) | [leetcode.com](https://leetcode.com/problems/minimum-number-of-pushes-to-type-word-i/) | [python](leetcode/easy/3014.%20Minimum%20Number%20of%20Pushes%20to%20Type%20Word%20I.py) |
| 3063 | Linked List Frequency | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/linked-list-frequency/) | [python](leetcode/easy/3063.%20Linked%20List%20Frequency.py) |
| 3069 | Distribute Elements Into Two Arrays I | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/distribute-elements-into-two-arrays-i/) | [python](leetcode/easy/3069.%20Distribute%20Elements%20Into%20Two%20Arrays%20I.py) |
| 3074 | Apple Redistribution into Boxes | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/apple-redistribution-into-boxes/) | [python](leetcode/easy/3074.%20Apple%20Redistribution%20into%20Boxes.py) |
| 3090 | Maximum Length Substring With Two Occurrences | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-length-substring-with-two-occurrences/) | [python](leetcode/easy/3090.%20Maximum%20Length%20Substring%20With%20Two%20Occurrences.py) |
| 3105 | Longest Strictly Increasing or Strictly Decreasing Subarray | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/longest-strictly-increasing-or-strictly-decreasing-subarray/) | [python](leetcode/easy/3105.%20Longest%20Strictly%20Increasing%20or%20Strictly%20Decreasing%20Subarray.py) |
| 3110 | Score of a String | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/score-of-a-string/) | [python](leetcode/easy/3110.%20Score%20of%20a%20String.py) |
| 3120 | Count the Number of Special Characters I | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/count-the-number-of-special-characters-i/) | [python](leetcode/easy/3120.%20Count%20the%20Number%20of%20Special%20Characters%20I.py) |
| 3190 | Find Minimum Operations to Make All Elements Divisible by Three | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/find-minimum-operations-to-make-all-elements-divisible-by-three) | [python](leetcode/easy/3190.%20Find%20Minimum%20Operations%20to%20Make%20All%20Elements%20Divisible%20by%20Three.py) |
| 3206 | Alternating Groups I | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/alternating-groups-i/) | [python](leetcode/easy/3206.%20Alternating%20Groups%20I.py) |
| 3289 | The Two Sneaky Numbers of Digitville | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/the-two-sneaky-numbers-of-digitville/) | [python](leetcode/easy/3289.%20The%20Two%20Sneaky%20Numbers%20of%20Digitville.py) |
| 3345 | Smallest Divisible Digit Product I | O(log n) | O(log n) | [leetcode.com](https://leetcode.com/problems/smallest-divisible-digit-product-i/) | [python](leetcode/easy/3345.%20Smallest%20Divisible%20Digit%20Product%20I.py) |
| 3349 | Adjacent Increasing Subarrays Detection I | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/adjacent-increasing-subarrays-detection-i/) | [python](leetcode/easy/3349.%20Adjacent%20Increasing%20Subarrays%20Detection%20I.py) |
| 3354 | Make Array Elements Equal to Zero | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/make-array-elements-equal-to-zero/) | [python](leetcode/easy/3354.%20Make%20Array%20Elements%20Equal%20to%20Zero.py) |
| 3364 | Minimum Positive Sum Subarray | O(n*m) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-positive-sum-subarray/) | [python](leetcode/easy/3364.%20Minimum%20Positive%20Sum%20Subarray.py) |
| 3370 | Smallest Number With All Set Bits | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/smallest-number-with-all-set-bits/) | [python](leetcode/easy/3370.%20Smallest%20Number%20With%20All%20Set%20Bits.py) |
| 3432 | Count Partitions with Even Sum Difference | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/count-partitions-with-even-sum-difference/) | [python](leetcode/easy/3432.%20Count%20Partitions%20with%20Even%20Sum%20Difference.py) |
| 3461 | Check If Digits Are Equal in String After Operations I | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/check-if-digits-are-equal-in-string-after-operations-i/) | [python](leetcode/easy/3461.%20Check%20If%20Digits%20Are%20Equal%20in%20String%20After%20Operations%20I.py) |
| 3483 | Unique 3-Digit Even Numbers | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/unique-3-digit-even-numbers/) | [python](leetcode/easy/3483.%20Unique%203-Digit%20Even%20Numbers.py) |
| 3512 | Minimum Operations to Make Array Sum Divisible by K | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-operations-to-make-array-sum-divisible-by-k) | [python](leetcode/easy/3512.%20Minimum%20Operations%20to%20Make%20Array%20Sum%20Divisible%20by%20K.py) |
| 3516 | Find Closest Person | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/find-closest-person/) | [python](leetcode/easy/3516.%20Find%20Closest%20Person.py) |
| 3541 | Find Most Frequent Vowel and Consonant | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/find-most-frequent-vowel-and-consonant/) | [python](leetcode/easy/3541.%20Find%20Most%20Frequent%20Vowel%20and%20Consonant.py) |
| 3550 | Smallest Index With Digit Sum Equal to Index | O(n log m) | O(1) | [leetcode.com](https://leetcode.com/problems/smallest-index-with-digit-sum-equal-to-index/) | [python](leetcode/easy/3550.%20Smallest%20Index%20With%20Digit%20Sum%20Equal%20to%20Index.py) |
| 3606 | Coupon Code Validator | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/coupon-code-validator/) | [python](leetcode/easy/3606.%20Coupon%20Code%20Validator.py) |
| 3622 | Check Divisibility by Digit Sum and Product | O(log n) | O(1) | [leetcode.com](https://leetcode.com/problems/check-divisibility-by-digit-sum-and-product/) | [python](leetcode/easy/3622.%20Check%20Divisibility%20by%20Digit%20Sum%20and%20Product.py) |
| 3633 | Earliest Finish Time for Land and Water Rides I | O(n+m) | O(1) | [leetcode.com](https://leetcode.com/problems/earliest-finish-time-for-land-and-water-rides-i/) | [python](leetcode/easy/3633.%20Earliest%20Finish%20Time%20for%20Land%20and%20Water%20Rides%20I.py) |
| 3643 | Flip Square Submatrix Vertically | O(k*k) | O(1) | [leetcode.com](https://leetcode.com/problems/flip-square-submatrix-vertically/) | [python](leetcode/easy/3643.%20Flip%20Square%20Submatrix%20Vertically.py) |
| 3658 | GCD of Odd and Even Sums | O(1) | O(1) | [leetcode.com](https://leetcode.com/problems/gcd-of-odd-and-even-sums/) | [python](leetcode/easy/3658.%20GCD%20of%20Odd%20and%20Even%20Sums.py) |
| 3718 | Smallest Missing Multiple of K | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/smallest-missing-multiple-of-k/) | [python](leetcode/easy/3718.%20Smallest%20Missing%20Multiple%20of%20K.py) |
| 3731 | Find Missing Elements | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/find-missing-elements/) | [python](leetcode/easy/3731.%20Find%20Missing%20Elements.py) |
| 3736 | Minimum Moves to Equal Array Elements III | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-moves-to-equal-array-elements-iii/) | [python](leetcode/easy/3736.%20Minimum%20Moves%20to%20Equal%20Array%20Elements%20III.py) |
| 3740 | Minimum Distance Between Three Equal Elements I | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-distance-between-three-equal-elements-i/) | [python](leetcode/easy/3740.%20Minimum%20Distance%20Between%20Three%20Equal%20Elements%20I.py) |
| 3745 | Maximize Expression of Three Elements | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximize-expression-of-three-elements/) | [python](leetcode/easy/3745.%20Maximize%20Expression%20of%20Three%20Elements.py) |
| 3750 | Minimum Number of Flips to Reverse Binary String | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-number-of-flips-to-reverse-binary-string/) | [python](leetcode/easy/3750.%20Minimum%20Number%20of%20Flips%20to%20Reverse%20Binary%20String.py) |
| 3754 | Concatenate Non-Zero Digits and Multiply by Sum I | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/concatenate-non-zero-digits-and-multiply-by-sum-i/) | [python](leetcode/easy/3754.%20Concatenate%20Non-Zero%20Digits%20and%20Multiply%20by%20Sum%20I.py) |
| 3769 | Sort Integers by Binary Reflection | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/sort-integers-by-binary-reflection) | [python](leetcode/easy/3769.%20Sort%20Integers%20by%20Binary%20Reflection.py) |
| 3774 | Absolute Difference Between Maximum and Minimum K Elements | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/absolute-difference-between-maximum-and-minimum-k-elements) | [python](leetcode/easy/3774.%20Absolute%20Difference%20Between%20Maximum%20and%20Minimum%20K%20Elements.py) |
| 3783 | Mirror Distance of an Integer | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/mirror-distance-of-an-integer) | [python](leetcode/easy/3783.%20Mirror%20Distance%20of%20an%20Integer.py) |
| 3794 | Reverse String Prefix | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/reverse-string-prefix/) | [python](leetcode/easy/3794.%20Reverse%20String%20Prefix.py) |
| 3798 | Largest Even Number | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/largest-even-number) | [python](leetcode/easy/3798.%20Largest%20Even%20Number.py) |
| 3803 | Count Residue Prefixes | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/count-residue-prefixes/) | [python](leetcode/easy/3803.%20Count%20Residue%20Prefixes.py) |
| 3813 | Vowel-Consonant Score | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/vowel-consonant-score/) | [python](leetcode/easy/3813.%20Vowel-Consonant%20Score.py) |
| 3823 | Reverse Letters Then Special Characters in a String | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/reverse-letters-then-special-characters-in-a-string/) | [python](leetcode/easy/3823.%20Reverse%20Letters%20Then%20Special%20Characters%20in%20a%20String.py) |
| 3827 | Count Monobit Integers | O(log n) | O(1) | [leetcode.com](https://leetcode.com/problems/count-monobit-integers/) | [python](leetcode/easy/3827.%20Count%20Monobit%20Integers.py) |
| 3833 | Count Dominant Indices | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/count-dominant-indices/) | [python](leetcode/easy/3833.%20Count%20Dominant%20Indices.py) |
| 3838 | Weighted Word Mapping | O(n*k) | O(n) | [leetcode.com](https://leetcode.com/problems/weighted-word-mapping/) | [python](leetcode/easy/3838.%20Weighted%20Word%20Mapping.py) |
| 3842 | Toggle Light Bulbs | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/toggle-light-bulbs/) | [python](leetcode/easy/3842.%20Toggle%20Light%20Bulbs.py) |
| 3852 | Smallest Pair With Different Frequencies | O(n*n) | O(n) | [leetcode.com](https://leetcode.com/problems/smallest-pair-with-different-frequencies/) | [python](leetcode/easy/3852.%20Smallest%20Pair%20With%20Different%20Frequencies.py) |
| 3856 | Trim Trailing Vowels | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/trim-trailing-vowels/) | [python](leetcode/easy/3856.%20Trim%20Trailing%20Vowels.py) |
| 3861 | Minimum Capacity Box | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-capacity-box/) | [python](leetcode/easy/3861.%20Minimum%20Capacity%20Box.py) |
| 3866 | First Unique Even Element | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/first-unique-even-element/) | [python](leetcode/easy/3866.%20First%20Unique%20Even%20Element.py) |
| 3870 | Count Commas in Range | O(1) | O(1) | [leetcode.com](https://leetcode.com/problems/count-commas-in-range/) | [python](leetcode/easy/3870.%20Count%20Commas%20in%20Range.py) |
| 3875 | Construct Uniform Parity Array I | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/construct-uniform-parity-array-i/) | [python](leetcode/easy/3875.%20Construct%20Uniform%20Parity%20Array%20I.py) |
| 3884 | First Matching Character From Both Ends | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/first-matching-character-from-both-ends/) | [python](leetcode/easy/3884.%20First%20Matching%20Character%20From%20Both%20Ends.py) |
| 3903 | Smallest Stable Index I | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/smallest-stable-index-i/) | [python](leetcode/easy/3903.%20Smallest%20Stable%20Index%20I.py) |
| 3963 | Create Grid With Exactly One Path | O(n * m) | O(n * m) | [leetcode.com](https://leetcode.com/problems/create-grid-with-exactly-one-path/) | [python](leetcode/easy/3963.%20Create%20Grid%20With%20Exactly%20One%20Path.py) |

### Hard
| Nr. | Challenge | Time | Space | Problem | Solution |
| --- | --- | --- | --- | --- | --- |
| 42 | Trapping Rain Water | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/trapping-rain-water/) | [python](leetcode/hard/42.%20Trapping%20Rain%20Water.py) |
| 84 | Largest Rectangle in Histogram | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/largest-rectangle-in-histogram/) | [python](leetcode/hard/84.%20Largest%20Rectangle%20in%20Histogram.py) |
| 85 | Maximal Rectangle | O(n* m) | O(n) | [leetcode.com](https://leetcode.com/problems/maximal-rectangle/) | [python](leetcode/hard/85.%20Maximal%20Rectangle.py) |
| 140 | Word Break II | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/word-break-ii/) | [python](leetcode/hard/140.%20Word%20Break%20II.py) |
| 154 | Find Minimum in Rotated Sorted Array II | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array-ii/) | [python](leetcode/hard/154.%20Find%20Minimum%20in%20Rotated%20Sorted%20Array%20II.py) |
| 305 | Number of Islands II | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/number-of-islands-ii/) | [python](leetcode/hard/305.%20Number%20of%20Islands%20II.py) |
| 407 | Trapping Rain Water II | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/trapping-rain-water-ii/) | [python](leetcode/hard/407.%20Trapping%20Rain%20Water%20II.py) |
| 514 | Freedom Trail | O(n*m) | O(m) | [leetcode.com](https://leetcode.com/problems/freedom-trail/) | [python](leetcode/hard/514.%20Freedom%20Trail.py) |
| 552 | Student Attendance Record II | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/student-attendance-record-ii/) | [python](leetcode/hard/552.%20Student%20Attendance%20Record%20II.py) |
| 761 | Special Binary String | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/special-binary-string/) | [python](leetcode/hard/761.%20Special%20Binary%20String.py) |
| 778 | Swim in Rising Water | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/swim-in-rising-water/) | [python](leetcode/hard/778.%20Swim%20in%20Rising%20Water.py) |
| 857 | Minimum Cost to Hire K Workers | O(n log n) | O(n) | [leetcode.com](https://leetcode.com/problems/minimum-cost-to-hire-k-workers/) | [python](leetcode/hard/857.%20Minimum%20Cost%20to%20Hire%20K%20Workers.py) |
| 940 | Distinct Subsequences II | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/distinct-subsequences-ii/) | [python](leetcode/hard/940.%20Distinct%20Subsequences%20II.py) |
| 960 | Delete Columns to Make Sorted III | O(n * m) | O(m) | [leetcode.com](https://leetcode.com/problems/delete-columns-to-make-sorted-iii/) | [python](leetcode/hard/960.%20Delete%20Columns%20to%20Make%20Sorted%20III.py) |
| 1289 | Minimum Falling Path Sum II | O(n*m) | O(n) | [leetcode.com](https://leetcode.com/problems/minimum-falling-path-sum-ii/) | [python](leetcode/hard/1289.%20Minimum%20Falling%20Path%20Sum%20II.py) |
| 1340 | Jump Game V | O(n * d) | O(n) | [leetcode.com](https://leetcode.com/problems/jump-game-v/) | [python](leetcode/hard/1340.%20Jump%20Game%20V.py) |
| 1345 | Jump Game IV | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/jump-game-iv/) | [python](leetcode/hard/1345.%20Jump%20Game%20IV.py) |
| 1354 | Construct Target Array With Multiple Sums | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/construct-target-array-with-multiple-sums/) | [python](leetcode/hard/1354.%20Construct%20Target%20Array%20With%20Multiple%20Sums.py) |
| 1458 | Max Dot Product of Two Subsequences | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/max-dot-product-of-two-subsequences) | [python](leetcode/hard/1458.%20Max%20Dot%20Product%20of%20Two%20Subsequences.py) |
| 1526 | Minimum Number of Increments on Subarrays to Form a Target Array (alt) | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-number-of-increments-on-subarrays-to-form-a-target-array/) | [python](leetcode/hard/1526.%20Minimum%20Number%20of%20Increments%20on%20Subarrays%20to%20Form%20a%20Target%20Array%20%28alt%29.py) |
| 1526 | Minimum Number of Increments on Subarrays to Form a Target Array | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-number-of-increments-on-subarrays-to-form-a-target-array/) | [python](leetcode/hard/1526.%20Minimum%20Number%20of%20Increments%20on%20Subarrays%20to%20Form%20a%20Target%20Array.py) |
| 1611 | Minimum One Bit Operations to Make Integers Zero | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-one-bit-operations-to-make-integers-zero) | [python](leetcode/hard/1611.%20Minimum%20One%20Bit%20Operations%20to%20Make%20Integers%20Zero.py) |
| 2092 | Find All People With Secret | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/find-all-people-with-secret/) | [python](leetcode/hard/2092.%20Find%20All%20People%20With%20Secret.py) |
| 2197 | Replace Non-Coprime Numbers in Array | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/replace-non-coprime-numbers-in-array/) | [python](leetcode/hard/2197.%20Replace%20Non-Coprime%20Numbers%20in%20Array.py) |
| 2402 | Meeting Rooms III | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/meeting-rooms-iii/) | [python](leetcode/hard/2402.%20Meeting%20Rooms%20III.py) |
| 2435 | Paths in Matrix Whose Sum Is Divisible by K | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/paths-in-matrix-whose-sum-is-divisible-by-k) | [python](leetcode/hard/2435.%20Paths%20in%20Matrix%20Whose%20Sum%20Is%20Divisible%20by%20K.py) |
| 2598 | Smallest Missing Non-negative Integer After Operations | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/smallest-missing-non-negative-integer-after-operations/) | [python](leetcode/hard/2598.%20Smallest%20Missing%20Non-negative%20Integer%20After%20Operations.py) |
| 2751 | Robot Collisions | O(n log n) | O(n) | [leetcode.com](https://leetcode.com/problems/robot-collisions/) | [python](leetcode/hard/2751.%20Robot%20Collisions.py) |
| 2872 | Maximum Number of K-Divisible Components | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-number-of-k-divisible-components/) | [python](leetcode/hard/2872.%20Maximum%20Number%20of%20K-Divisible%20Components.py) |
| 2977 | Minimum Cost to Convert String II | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-cost-to-convert-string-ii/) | [python](leetcode/hard/2977.%20Minimum%20Cost%20to%20Convert%20String%20II.py) |
| 3027 | Find the Number of Ways to Place People II | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/find-the-number-of-ways-to-place-people-ii/) | [python](leetcode/hard/3027.%20Find%20the%20Number%20of%20Ways%20to%20Place%20People%20II.py) |
| 3093 | Longest Common Suffix Queries | O((n+m)*l) | O(n*l) | [leetcode.com](https://leetcode.com/problems/longest-common-suffix-queries/) | [python](leetcode/hard/3093.%20Longest%20Common%20Suffix%20Queries.py) |
| 3347 | Maximum Frequency of an Element After Performing Operations II | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-frequency-of-an-element-after-performing-operations-ii/) | [python](leetcode/hard/3347.%20Maximum%20Frequency%20of%20an%20Element%20After%20Performing%20Operations%20II.py) |
| 3474 | Lexicographically Smallest Generated String | O(n*m) | O(n+m) | [leetcode.com](https://leetcode.com/problems/lexicographically-smallest-generated-string/) | [python](leetcode/hard/3474.%20Lexicographically%20Smallest%20Generated%20String.py) |
| 3534 | Path Existence Queries in a Graph II | O((n + q) log n) | O(n log n) | [leetcode.com](https://leetcode.com/problems/path-existence-queries-in-a-graph-ii/) | [python](leetcode/hard/3534.%20Path%20Existence%20Queries%20in%20a%20Graph%20II.py) |
| 3620 | Network Recovery Pathways | O((n + m) * log k) | O(n + m) | [leetcode.com](https://leetcode.com/problems/network-recovery-pathways/) | [python](leetcode/hard/3620.%20Network%20Recovery%20Pathways.py) |
| 3666 | Minimum Operations to Equalize Binary String | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-operations-to-equalize-binary-string/) | [python](leetcode/hard/3666.%20Minimum%20Operations%20to%20Equalize%20Binary%20String.py) |

### Medium
| Nr. | Challenge | Time | Space | Problem | Solution |
| --- | --- | --- | --- | --- | --- |
| 11 | Container With Most Water | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/container-with-most-water/) | [python](leetcode/medium/11.%20Container%20With%20Most%20Water.py) |
| 33 | Search in Rotated Sorted Array | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/search-in-rotated-sorted-array/) | [python](leetcode/medium/33.%20Search%20in%20Rotated%20Sorted%20Array.py) |
| 48 | Rotate Image | O(n*n) | O(1) | [leetcode.com](https://leetcode.com/problems/rotate-image/) | [python](leetcode/medium/48.%20Rotate%20Image.py) |
| 49 | Group Anagrams | O(n*m) | O(n*m) | [leetcode.com](https://leetcode.com/problems/group-anagrams/) | [python](leetcode/medium/49.%20Group%20Anagrams.py) |
| 56 | Merge Intervals | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/merge-intervals/description/) | [python](leetcode/medium/56.%20Merge%20Intervals.py) |
| 61 | Rotate List | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/rotate-list/) | [python](leetcode/medium/61.%20Rotate%20List.py) |
| 75 | Sort Colors | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/sort-colors/) | [python](leetcode/medium/75.%20Sort%20Colors.py) |
| 106 | Construct Binary Tree from Inorder and Postorder Traversal | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal/) | [python](leetcode/medium/106.%20Construct%20Binary%20Tree%20from%20Inorder%20and%20Postorder%20Traversal.py) |
| 120 | Triangle | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/triangle/) | [python](leetcode/medium/120.%20Triangle.py) |
| 129 | Sum Root to Leaf Numbers | O(n) | O(h) | [leetcode.com](https://leetcode.com/problems/sum-root-to-leaf-numbers/) | [python](leetcode/medium/129.%20Sum%20Root%20to%20Leaf%20Numbers.py) |
| 131 | Palindrome Partitioning | O(n*n) | O(n*n) | [leetcode.com](https://leetcode.com/problems/palindrome-partitioning/) | [python](leetcode/medium/131.%20Palindrome%20Partitioning.py) |
| 143 | Reorder List | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/reorder-list/) | [python](leetcode/medium/143.%20Reorder%20List.py) |
| 147 | Insertion Sort List | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/insertion-sort-list/) | [python](leetcode/medium/147.%20Insertion%20Sort%20List.py) |
| 159 | Longest Substring with At Most Two Distinct Characters | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/longest-substring-with-at-most-two-distinct-characters/) | [python](leetcode/medium/159.%20Longest%20Substring%20with%20At%20Most%20Two%20Distinct%20Characters.py) |
| 165 | Compare Version Numbers | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/compare-version-numbers/) | [python](leetcode/medium/165.%20Compare%20Version%20Numbers.py) |
| 166 | Fraction to Recurring Decimal | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/fraction-to-recurring-decimal/) | [python](leetcode/medium/166.%20Fraction%20to%20Recurring%20Decimal.py) |
| 179 | Largest Number | O(n log n) | O(n) | [leetcode.com](https://leetcode.com/problems/largest-number/) | [python](leetcode/medium/179.%20Largest%20Number.py) |
| 200 | Number of Islands | O(n*m) | O(n*m) | [leetcode.com](https://leetcode.com/problems/number-of-islands/) | [python](leetcode/medium/200.%20Number%20of%20Islands.py) |
| 215 | Kth Largest Element in an Array | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/kth-largest-element-in-an-array/) | [python](leetcode/medium/215.%20Kth%20Largest%20Element%20in%20an%20Array.py) |
| 238 | Product of Array Except Self | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/product-of-array-except-self/) | [python](leetcode/medium/238.%20Product%20of%20Array%20Except%20Self.py) |
| 255 | Verify Preorder Sequence in Binary Search Tree | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/verify-preorder-sequence-in-binary-search-tree/) | [python](leetcode/medium/255.%20Verify%20Preorder%20Sequence%20in%20Binary%20Search%20Tree.py) |
| 260 | Single Number III | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/single-number-iii/) | [python](leetcode/medium/260.%20Single%20Number%20III.py) |
| 310 | Minimum Height Trees | O(n*h) | O(n) | [leetcode.com](https://leetcode.com/problems/minimum-height-trees/) | [python](leetcode/medium/310.%20Minimum%20Height%20Trees.py) |
| 340 | Longest Substring with At Most K Distinct Characters | O(n) | O(k) | [leetcode.com](https://leetcode.com/problems/longest-substring-with-at-most-k-distinct-characters/) | [python](leetcode/medium/340.%20Longest%20Substring%20with%20At%20Most%20K%20Distinct%20Characters.py) |
| 373 | Find K Pairs with Smallest Sums | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/find-k-pairs-with-smallest-sums/) | [python](leetcode/medium/373.%20Find%20K%20Pairs%20with%20Smallest%20Sums.py) |
| 417 | Pacific Atlantic Water Flow | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/pacific-atlantic-water-flow/) | [python](leetcode/medium/417.%20Pacific%20Atlantic%20Water%20Flow.py) |
| 442 | Find All Duplicates in an Array | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/find-all-duplicates-in-an-array/) | [python](leetcode/medium/442.%20Find%20All%20Duplicates%20in%20an%20Array.py) |
| 462 | Minimum Moves to Equal Array Elements II | O(n log n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-moves-to-equal-array-elements-ii/) | [python](leetcode/medium/462.%20Minimum%20Moves%20to%20Equal%20Array%20Elements%20II.py) |
| 474 | Ones and Zeroes | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/ones-and-zeroes/) | [python](leetcode/medium/474.%20Ones%20and%20Zeroes.py) |
| 481 | Magical String | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/magical-string/) | [python](leetcode/medium/481.%20Magical%20String.py) |
| 486 | Predict the Winner | O(2^n) | O(n) | [leetcode.com](https://leetcode.com/problems/predict-the-winner/) | [python](leetcode/medium/486.%20Predict%20the%20Winner.py) |
| 611 | Valid Triangle Number | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/valid-triangle-number/) | [python](leetcode/medium/611.%20Valid%20Triangle%20Number.py) |
| 623 | Add One Row to Tree | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/add-one-row-to-tree/) | [python](leetcode/medium/623.%20Add%20One%20Row%20to%20Tree.py) |
| 633 | Sum of Square Numbers | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/sum-of-square-numbers/) | [python](leetcode/medium/633.%20Sum%20of%20Square%20Numbers.py) |
| 648 | Replace Words | O(n*m) | O(n+m) | [leetcode.com](https://leetcode.com/problems/replace-words/) | [python](leetcode/medium/648.%20Replace%20Words.py) |
| 678 | Valid Parenthesis String | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/valid-parenthesis-string/) | [python](leetcode/medium/678.%20Valid%20Parenthesis%20String.py) |
| 686 | Repeated String Match | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/repeated-string-match/) | [python](leetcode/medium/686.%20Repeated%20String%20Match.py) |
| 713 | Subarray Product Less Than K | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/subarray-product-less-than-k/) | [python](leetcode/medium/713.%20Subarray%20Product%20Less%20Than%20K.py) |
| 752 | Open the Lock | O(1) | O(1) | [leetcode.com](https://leetcode.com/problems/open-the-lock/) | [python](leetcode/medium/752.%20Open%20the%20Lock.py) |
| 756 | Pyramid Transition Matrix | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/pyramid-transition-matrix/) | [python](leetcode/medium/756.%20Pyramid%20Transition%20Matrix.py) |
| 799 | Champagne Tower | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/champagne-tower/) | [python](leetcode/medium/799.%20Champagne%20Tower.py) |
| 831 | Masking Personal Information | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/masking-personal-information/) | [python](leetcode/medium/831.%20Masking%20Personal%20Information.py) |
| 835 | Image Overlap | O(n^4) | O(1) | [leetcode.com](https://leetcode.com/problems/image-overlap/) | [python](leetcode/medium/835.%20Image%20Overlap.py) |
| 840 | Magic Squares In Grid | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/magic-squares-in-grid) | [python](leetcode/medium/840.%20Magic%20Squares%20In%20Grid.py) |
| 852 | Peak Index in a Mountain Array | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/peak-index-in-a-mountain-array/description/) | [python](leetcode/medium/852.%20Peak%20Index%20in%20a%20Mountain%20Array.py) |
| 856 | Score of Parentheses | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/score-of-parentheses) | [python](leetcode/medium/856.%20Score%20of%20Parentheses.py) |
| 861 | Score After Flipping Matrix | O(n * m) | O(1) | [leetcode.com](https://leetcode.com/problems/score-after-flipping-matrix/) | [python](leetcode/medium/861.%20Score%20After%20Flipping%20Matrix.py) |
| 865 | Smallest Subtree with all the Deepest Nodes | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/smallest-subtree-with-all-the-deepest-nodes) | [python](leetcode/medium/865.%20Smallest%20Subtree%20with%20all%20the%20Deepest%20Nodes.py) |
| 874 | Walking Robot Simulation | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/walking-robot-simulation/description) | [python](leetcode/medium/874.%20Walking%20Robot%20Simulation.py) |
| 877 | Stone Game | O(1) | O(1) | [leetcode.com](https://leetcode.com/problems/stone-game/) | [python](leetcode/medium/877.%20Stone%20Game.py) |
| 912 | Sort an Array | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/sort-an-array/description/) | [python](leetcode/medium/912.%20Sort%20an%20Array.py) |
| 948 | Bag of Tokens | O(n log n) | O(1) | [leetcode.com](https://leetcode.com/problems/bag-of-tokens/) | [python](leetcode/medium/948.%20Bag%20of%20Tokens.py) |
| 950 | Reveal Cards In Increasing Order | O(n log n) | O(n) | [leetcode.com](https://leetcode.com/problems/reveal-cards-in-increasing-order/) | [python](leetcode/medium/950.%20Reveal%20Cards%20In%20Increasing%20Order.py) |
| 951 | Flip Equivalent Binary Trees | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/flip-equivalent-binary-trees/) | [python](leetcode/medium/951.%20Flip%20Equivalent%20Binary%20Trees.py) |
| 955 | Delete Columns to Make Sorted II | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/delete-columns-to-make-sorted-ii/) | [python](leetcode/medium/955.%20Delete%20Columns%20to%20Make%20Sorted%20II.py) |
| 966 | Vowel Spellchecker | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/vowel-spellchecker/) | [python](leetcode/medium/966.%20Vowel%20Spellchecker.py) |
| 979 | Distribute Coins in Binary Tree | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/distribute-coins-in-binary-tree/) | [python](leetcode/medium/979.%20Distribute%20Coins%20in%20Binary%20Tree.py) |
| 988 | Smallest String Starting From Leaf | O(n*h) | O(h) | [leetcode.com](https://leetcode.com/problems/smallest-string-starting-from-leaf/) | [python](leetcode/medium/988.%20Smallest%20String%20Starting%20From%20Leaf.py) |
| 1015 | Smallest Integer Divisible by K | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/smallest-integer-divisible-by-k) | [python](leetcode/medium/1015.%20Smallest%20Integer%20Divisible%20by%20K.py) |
| 1052 | Grumpy Bookstore Owner | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/grumpy-bookstore-owner/) | [python](leetcode/medium/1052.%20Grumpy%20Bookstore%20Owner.py) |
| 1081 | Smallest Subsequence of Distinct Characters | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/smallest-subsequence-of-distinct-characters/) | [python](leetcode/medium/1081.%20Smallest%20Subsequence%20of%20Distinct%20Characters.py) |
| 1110 | Delete Nodes And Return Forest | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/delete-nodes-and-return-forest/) | [python](leetcode/medium/1110.%20Delete%20Nodes%20And%20Return%20Forest.py) |
| 1161 | Maximum Level Sum of a Binary Tree | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-level-sum-of-a-binary-tree) | [python](leetcode/medium/1161.%20Maximum%20Level%20Sum%20of%20a%20Binary%20Tree.py) |
| 1167 | Minimum Cost to Connect Sticks | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-cost-to-connect-sticks) | [python](leetcode/medium/1167.%20Minimum%20Cost%20to%20Connect%20Sticks.py) |
| 1190 | Reverse Substrings Between Each Pair of Parentheses | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/reverse-substrings-between-each-pair-of-parentheses/) | [python](leetcode/medium/1190.%20Reverse%20Substrings%20Between%20Each%20Pair%20of%20Parentheses.py) |
| 1208 | Get Equal Substrings Within Budget | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/get-equal-substrings-within-budget/) | [python](leetcode/medium/1208.%20Get%20Equal%20Substrings%20Within%20Budget.py) |
| 1219 | Path with Maximum Gold | O((n*m)*4^(n*m)) | O(n*m) | [leetcode.com](https://leetcode.com/problems/path-with-maximum-gold/) | [python](leetcode/medium/1219.%20Path%20with%20Maximum%20Gold.py) |
| 1233 | Remove Sub-Folders from the Filesystem | O(n * m) | O(n * m) | [leetcode.com](https://leetcode.com/problems/remove-sub-folders-from-the-filesystem/) | [python](leetcode/medium/1233.%20Remove%20Sub-Folders%20from%20the%20Filesystem.py) |
| 1248 | Count Number of Nice Subarrays | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/count-number-of-nice-subarrays/) | [python](leetcode/medium/1248.%20Count%20Number%20of%20Nice%20Subarrays.py) |
| 1249 | Minimum Remove to Make Valid Parentheses | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses/) | [python](leetcode/medium/1249.%20Minimum%20Remove%20to%20Make%20Valid%20Parentheses.py) |
| 1262 | Greatest Sum Divisible by Three | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/greatest-sum-divisible-by-three/) | [python](leetcode/medium/1262.%20Greatest%20Sum%20Divisible%20by%20Three.py) |
| 1267 | Count Servers that Communicate | O(n*m) | O(n+m) | [leetcode.com](https://leetcode.com/problems/count-servers-that-communicate/) | [python](leetcode/medium/1267.%20Count%20Servers%20that%20Communicate.py) |
| 1288 | Remove Covered Intervals | O(n log n) | O(1) | [leetcode.com](https://leetcode.com/problems/remove-covered-intervals/) | [python](leetcode/medium/1288.%20Remove%20Covered%20Intervals.py) |
| 1291 | Sequential Digits | O(1) | O(1) | [leetcode.com](https://leetcode.com/problems/sequential-digits/) | [python](leetcode/medium/1291.%20Sequential%20Digits.py) |
| 1292 | Maximum Side Length of a Square with Sum Less than or Equal to Threshold | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-side-length-of-a-square-with-sum-less-than-or-equal-to-threshold) | [python](leetcode/medium/1292.%20Maximum%20Side%20Length%20of%20a%20Square%20with%20Sum%20Less%20than%20or%20Equal%20to%20Threshold.py) |
| 1306 | Jump Game III | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/jump-game-iii/) | [python](leetcode/medium/1306.%20Jump%20Game%20III.py) |
| 1339 | Maximum Product of Splitted Binary Tree | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-product-of-splitted-binary-tree/) | [python](leetcode/medium/1339.%20Maximum%20Product%20of%20Splitted%20Binary%20Tree.py) |
| 1344 | Angle Between Hands of a Clock | O(1) | O(1) | [leetcode.com](https://leetcode.com/problems/angle-between-hands-of-a-clock/) | [python](leetcode/medium/1344.%20Angle%20Between%20Hands%20of%20a%20Clock.py) |
| 1382 | Balance a Binary Search Tree | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/balance-a-binary-search-tree/) | [python](leetcode/medium/1382.%20Balance%20a%20Binary%20Search%20Tree.py) |
| 1390 | Four Divisors | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/four-divisors) | [python](leetcode/medium/1390.%20Four%20Divisors.py) |
| 1391 | Check if There is a Valid Path in a Grid | O(n*m) | O(n*m) | [leetcode.com](https://leetcode.com/problems/check-if-there-is-a-valid-path-in-a-grid/) | [python](leetcode/medium/1391.%20Check%20if%20There%20is%20a%20Valid%20Path%20in%20a%20Grid.py) |
| 1401 | Circle and Rectangle Overlapping | O(1) | O(1) | [leetcode.com](https://leetcode.com/problems/circle-and-rectangle-overlapping/) | [python](leetcode/medium/1401.%20Circle%20and%20Rectangle%20Overlapping.py) |
| 1404 | Number of Steps to Reduce a Number in Binary | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/number-of-steps-to-reduce-a-number-in-binary/) | [python](leetcode/medium/1404.%20Number%20of%20Steps%20to%20Reduce%20a%20Number%20in%20Binary.py) |
| 1415 | The k-th Lexicographical String of All Happy Strings of Length n | O(2^n) | O(n) | [leetcode.com](https://leetcode.com/problems/the-k-th-lexicographical-string-of-all-happy-strings-of-length-n/) | [python](leetcode/medium/1415.%20The%20k-th%20Lexicographical%20String%20of%20All%20Happy%20Strings%20of%20Length%20n.py) |
| 1429 | First Unique Number | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/first-unique-number/) | [python](leetcode/medium/1429.%20First%20Unique%20Number.py) |
| 1438 | Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/) | [python](leetcode/medium/1438.%20Longest%20Continuous%20Subarray%20With%20Absolute%20Diff%20Less%20Than%20or%20Equal%20to%20Limit.py) |
| 1461 | Check If a String Contains All Binary Codes of Size K | O(n*n) | O(n*n) | [leetcode.com](https://leetcode.com/problems/check-if-a-string-contains-all-binary-codes-of-size-k/) | [python](leetcode/medium/1461.%20Check%20If%20a%20String%20Contains%20All%20Binary%20Codes%20of%20Size%20K.py) |
| 1477 | Find Two Non-overlapping Sub-arrays Each With Target Sum | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/find-two-non-overlapping-sub-arrays-each-with-target-sum/) | [python](leetcode/medium/1477.%20Find%20Two%20Non-overlapping%20Sub-arrays%20Each%20With%20Target%20Sum.py) |
| 1488 | Avoid Flood in The City | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/avoid-flood-in-the-city/) | [python](leetcode/medium/1488.%20Avoid%20Flood%20in%20The%20City.py) |
| 1509 | Minimum Difference Between Largest and Small | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-difference-between-largest-and-small/) | [python](leetcode/medium/1509.%20Minimum%20Difference%20Between%20Largest%20and%20Small.py) |
| 1513 | Number of Substrings With Only 1s | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/number-of-substrings-with-only-1s/) | [python](leetcode/medium/1513.%20Number%20of%20Substrings%20With%20Only%201s.py) |
| 1524 | Number of Sub-arrays With Odd Sum | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/number-of-sub-arrays-with-odd-sum/) | [python](leetcode/medium/1524.%20Number%20of%20Sub-arrays%20With%20Odd%20Sum.py) |
| 1536 | Minimum Swaps to Arrange a Binary Grid | O(n*n) | O(n) | [leetcode.com](https://leetcode.com/problems/minimum-swaps-to-arrange-a-binary-grid/) | [python](leetcode/medium/1536.%20Minimum%20Swaps%20to%20Arrange%20a%20Binary%20Grid.py) |
| 1559 | Detect Cycles in 2D Grid | O(n*m) | O(n*m) | [leetcode.com](https://leetcode.com/problems/detect-cycles-in-2d-grid/) | [python](leetcode/medium/1559.%20Detect%20Cycles%20in%202D%20Grid.py) |
| 1580 | Put Boxes Into the Warehouse II | O(n log n) | O(1) | [leetcode.com](https://leetcode.com/problems/put-boxes-into-the-warehouse-ii/) | [python](leetcode/medium/1580.%20Put%20Boxes%20Into%20the%20Warehouse%20II.py) |
| 1594 | Maximum Non Negative Product in a Matrix | O(n*m) | O(n) | [leetcode.com](https://leetcode.com/problems/maximum-non-negative-product-in-a-matrix/) | [python](leetcode/medium/1594.%20Maximum%20Non%20Negative%20Product%20in%20a%20Matrix.py) |
| 1609 | - Even Odd Tree | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/even-odd-tree/) | [python](leetcode/medium/1609%20-%20Even%20Odd%20Tree.py) |
| 1625 | Lexicographically Smallest String After Applying Operations | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/lexicographically-smallest-string-after-applying-operations/) | [python](leetcode/medium/1625.%20Lexicographically%20Smallest%20String%20After%20Applying%20Operations.py) |
| 1653 | Minimum Deletions to Make String Balanced | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-deletions-to-make-string-balanced/) | [python](leetcode/medium/1653.%20Minimum%20Deletions%20to%20Make%20String%20Balanced.py) |
| 1664 | Ways to Make a Fair Array | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/ways-to-make-a-fair-array/) | [python](leetcode/medium/1664.%20Ways%20to%20Make%20a%20Fair%20Array.py) |
| 1680 | Concatenation of Consecutive Binary Numbers | O(n log n) | O(n log n) | [leetcode.com](https://leetcode.com/problems/concatenation-of-consecutive-binary-numbers/) | [python](leetcode/medium/1680.%20Concatenation%20of%20Consecutive%20Binary%20Numbers.py) |
| 1689 | Partitioning Into Minimum Number Of Deci-Binary Numbers | O(log n) | O(1) | [leetcode.com](https://leetcode.com/problems/partitioning-into-minimum-number-of-deci-binary-numbers/) | [python](leetcode/medium/1689.%20Partitioning%20Into%20Minimum%20Number%20Of%20Deci-Binary%20Numbers.py) |
| 1701 | Average Waiting Time | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/average-waiting-time/) | [python](leetcode/medium/1701.%20Average%20Waiting%20Time.py) |
| 1727 | Largest Submatrix With Rearrangements | O(n^2 log n) | O(n) | [leetcode.com](https://leetcode.com/problems/largest-submatrix-with-rearrangements/) | [python](leetcode/medium/1727.%20Largest%20Submatrix%20With%20Rearrangements.py) |
| 1733 | Minimum Number of People to Teach | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-number-of-people-to-teach/) | [python](leetcode/medium/1733.%20Minimum%20Number%20of%20People%20to%20Teach.py) |
| 1740 | Find Distance in a Binary Tree | O(n) | O(m) | [leetcode.com](https://leetcode.com/problems/find-distance-in-a-binary-tree/) | [python](leetcode/medium/1740.%20Find%20Distance%20in%20a%20Binary%20Tree.py) |
| 1792 | Maximum Average Pass Ratio | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-average-pass-ratio/) | [python](leetcode/medium/1792.%20Maximum%20Average%20Pass%20Ratio.py) |
| 1807 | Evaluate the Bracket Pairs of a String | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/evaluate-the-bracket-pairs-of-a-string/) | [python](leetcode/medium/1807.%20Evaluate%20the%20Bracket%20Pairs%20of%20a%20String.py) |
| 1833 | Maximum Ice Cream Bars | O(n log n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-ice-cream-bars/) | [python](leetcode/medium/1833.%20Maximum%20Ice%20Cream%20Bars.py) |
| 1846 | Maximum Element After Decreasing and Rearranging | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/maximum-element-after-decreasing-and-rearranging/) | [python](leetcode/medium/1846.%20Maximum%20Element%20After%20Decreasing%20and%20Rearranging.py) |
| 1871 | Jump Game VII | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/jump-game-vii/) | [python](leetcode/medium/1871.%20Jump%20Game%20VII.py) |
| 1882 | Process Tasks Using Servers | O(n log n + m log n) | O(n+m) | [leetcode.com](https://leetcode.com/problems/process-tasks-using-servers/) | [python](leetcode/medium/1882.%20Process%20Tasks%20Using%20Servers.py) |
| 1914 | Cyclically Rotating a Grid | O(n*m) | O(n+m) | [leetcode.com](https://leetcode.com/problems/cyclically-rotating-a-grid/) | [python](leetcode/medium/1914.%20Cyclically%20Rotating%20a%20Grid.py) |
| 1930 | Unique Length-3 Palindromic Subsequences | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/unique-length-3-palindromic-subsequences/) | [python](leetcode/medium/1930.%20Unique%20Length-3%20Palindromic%20Subsequences.py) |
| 1975 | Maximum Matrix Sum | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-matrix-sum) | [python](leetcode/medium/1975.%20Maximum%20Matrix%20Sum.py) |
| 1980 | Find Unique Binary String | O(n*k) | O(n*k) | [leetcode.com](https://leetcode.com/problems/find-unique-binary-string/) | [python](leetcode/medium/1980.%20Find%20Unique%20Binary%20String.py) |
| 1992 | Find All Groups of Farmland | O(n*m) | O(n*m) | [leetcode.com](https://leetcode.com/problems/find-all-groups-of-farmland/) | [python](leetcode/medium/1992.%20Find%20All%20Groups%20of%20Farmland.py) |
| 2033 | Minimum Operations to Make a Uni-Value Grid | O(n*m) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-operations-to-make-a-uni-value-grid/) | [python](leetcode/medium/2033.%20Minimum%20Operations%20to%20Make%20a%20Uni-Value%20Grid.py) |
| 2048 | Next Greater Numerically Balanced Number | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/next-greater-numerically-balanced-number/) | [python](leetcode/medium/2048.%20Next%20Greater%20Numerically%20Balanced%20Number.py) |
| 2054 | Two Best Non-Overlapping Events | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/two-best-non-overlapping-events/description/) | [python](leetcode/medium/2054.%20Two%20Best%20Non-Overlapping%20Events.py) |
| 2058 | Find the Minimum and Maximum Number of Nodes Between Critical Points | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/find-the-minimum-and-maximum-number-of-nodes-between-critical-points/) | [python](leetcode/medium/2058.%20Find%20the%20Minimum%20and%20Maximum%20Number%20of%20Nodes%20Between%20Critical%20Points.py) |
| 2061 | Number of Spaces Cleaning Robot Cleaned | O(n * m) | O(n * m) | [leetcode.com](https://leetcode.com/problems/number-of-spaces-cleaning-robot-cleaned/) | [python](leetcode/medium/2061.%20Number%20of%20Spaces%20Cleaning%20Robot%20Cleaned.py) |
| 2069 | Walking Robot Simulation II | O(n + m) | O(1) | [leetcode.com](https://leetcode.com/problems/walking-robot-simulation-ii/) | [python](leetcode/medium/2069.%20Walking%20Robot%20Simulation%20II.py) |
| 2091 | Removing Minimum and Maximum From Array | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/removing-minimum-and-maximum-from-array/) | [python](leetcode/medium/2091.%20Removing%20Minimum%20and%20Maximum%20From%20Array.py) |
| 2095 | Delete the Middle Node of a Linked List | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/delete-the-middle-node-of-a-linked-list/) | [python](leetcode/medium/2095.%20Delete%20the%20Middle%20Node%20of%20a%20Linked%20List.py) |
| 2096 | Step-By-Step Directions From a Binary Tree Node to Another | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/step-by-step-directions-from-a-binary-tree-node-to-another/) | [python](leetcode/medium/2096.%20Step-By-Step%20Directions%20From%20a%20Binary%20Tree%20Node%20to%20Another.py) |
| 2110 | Number of Smooth Descent Periods of a Stock | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/number-of-smooth-descent-periods-of-a-stock/) | [python](leetcode/medium/2110.%20Number%20of%20Smooth%20Descent%20Periods%20of%20a%20Stock.py) |
| 2125 | Number of Laser Beams in a Bank | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/number-of-laser-beams-in-a-bank/) | [python](leetcode/medium/2125.%20Number%20of%20Laser%20Beams%20in%20a%20Bank.py) |
| 2130 | Maximum Twin Sum of a Linked List | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-twin-sum-of-a-linked-list/) | [python](leetcode/medium/2130.%20Maximum%20Twin%20Sum%20of%20a%20Linked%20List.py) |
| 2161 | Partition Array According to Given Pivot | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/partition-array-according-to-given-pivot/) | [python](leetcode/medium/2161.%20Partition%20Array%20According%20to%20Given%20Pivot.py) |
| 2181 | Merge Nodes in Between Zeros | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/merge-nodes-in-between-zeros/) | [python](leetcode/medium/2181.%20Merge%20Nodes%20in%20Between%20Zeros.py) |
| 2196 | Create Binary Tree From Descriptions | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/create-binary-tree-from-descriptions/) | [python](leetcode/medium/2196.%20Create%20Binary%20Tree%20From%20Descriptions.py) |
| 2211 | Count Collisions on a Road | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/count-collisions-on-a-road) | [python](leetcode/medium/2211.%20Count%20Collisions%20on%20a%20Road.py) |
| 2221 | Find Triangular Sum of an Array | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/find-triangular-sum-of-an-array/) | [python](leetcode/medium/2221.%20Find%20Triangular%20Sum%20of%20an%20Array.py) |
| 2257 | Count Unguarded Cells in the Grid | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/count-unguarded-cells-in-the-grid/) | [python](leetcode/medium/2257.%20Count%20Unguarded%20Cells%20in%20the%20Grid.py) |
| 2265 | Count Nodes Equal to Average of Subtree | O(n) | O(h) | [leetcode.com](https://leetcode.com/problems/count-nodes-equal-to-average-of-subtree/) | [python](leetcode/medium/2265.%20Count%20Nodes%20Equal%20to%20Average%20of%20Subtree.py) |
| 2300 | Successful Pairs of Spells and Potions | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/successful-pairs-of-spells-and-potions/) | [python](leetcode/medium/2300.%20Successful%20Pairs%20of%20Spells%20and%20Potions.py) |
| 2353 | Design a Food Rating System | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/design-a-food-rating-system/) | [python](leetcode/medium/2353.%20Design%20a%20Food%20Rating%20System.py) |
| 2370 | Longest Ideal Subsequence | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/longest-ideal-subsequence/) | [python](leetcode/medium/2370.%20Longest%20Ideal%20Subsequence.py) |
| 2452 | Words Within Two Edits of Dictionary | O(m*l + n*l) | O(m*l) | [leetcode.com](https://leetcode.com/problems/words-within-two-edits-of-dictionary/) | [python](leetcode/medium/2452.%20Words%20Within%20Two%20Edits%20of%20Dictionary.py) |
| 2483 | Minimum Penalty for a Shop | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-penalty-for-a-shop) | [python](leetcode/medium/2483.%20Minimum%20Penalty%20for%20a%20Shop.py) |
| 2486 | Append Characters to String to Make Subsequence | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/append-characters-to-string-to-make-subsequence/) | [python](leetcode/medium/2486.%20Append%20Characters%20to%20String%20to%20Make%20Subsequence.py) |
| 2536 | Increment Submatrices by One | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/increment-submatrices-by-one) | [python](leetcode/medium/2536.%20Increment%20Submatrices%20by%20One.py) |
| 2615 | Sum of Distances | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/sum-of-distances/) | [python](leetcode/medium/2615.%20Sum%20of%20Distances.py) |
| 2641 | Cousins in Binary Tree II | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/cousins-in-binary-tree-ii/) | [python](leetcode/medium/2641.%20Cousins%20in%20Binary%20Tree%20II.py) |
| 2657 | Find the Prefix Common Array of Two Arrays | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/find-the-prefix-common-array-of-two-arrays/) | [python](leetcode/medium/2657.%20Find%20the%20Prefix%20Common%20Array%20of%20Two%20Arrays.py) |
| 2664 | The Knight’s Tour | O(8^(n*m)) | O(n*m) | [leetcode.com](https://leetcode.com/problems/the-knight-s-tour/) | [python](leetcode/medium/2664.%20The%20Knight%E2%80%99s%20Tour.py) |
| 2684 | Maximum Number of Moves in a Grid | O(n*m) | O(n*m) | [leetcode.com](https://leetcode.com/problems/maximum-number-of-moves-in-a-grid/) | [python](leetcode/medium/2684.%20Maximum%20Number%20of%20Moves%20in%20a%20Grid.py) |
| 2685 | Count the Number of Complete Components | O(n + m) | O(n + m) | [leetcode.com](https://leetcode.com/problems/count-the-number-of-complete-components/) | [python](leetcode/medium/2685.%20Count%20the%20Number%20of%20Complete%20Components.py) |
| 2743 | Count Substrings Without Repeating Character | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/count-substrings-without-repeating-character/) | [python](leetcode/medium/2743.%20Count%20Substrings%20Without%20Repeating%20Character.py) |
| 2749 | Minimum Operations to Make the Integer Zero | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-operations-to-make-the-integer-zero/) | [python](leetcode/medium/2749.%20Minimum%20Operations%20to%20Make%20the%20Integer%20Zero.py) |
| 2785 | Sort Vowels in a String | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/sort-vowels-in-a-string/) | [python](leetcode/medium/2785.%20Sort%20Vowels%20in%20a%20String.py) |
| 2816 | Double a Number Represented as a Linked List | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/double-a-number-represented-as-a-linked-list/) | [python](leetcode/medium/2816.%20Double%20a%20Number%20Represented%20as%20a%20Linked%20List.py) |
| 2904 | Shortest and Lexicographically Smallest Beautiful String | O(n*k) | O(n) | [leetcode.com](https://leetcode.com/problems/shortest-and-lexicographically-smallest-beautiful-string/) | [python](leetcode/medium/2904.%20Shortest%20and%20Lexicographically%20Smallest%20Beautiful%20String.py) |
| 2906 | Construct Product Matrix | O(n*m) | O(n*m) | [leetcode.com](https://leetcode.com/problems/construct-product-matrix/) | [python](leetcode/medium/2906.%20Construct%20Product%20Matrix.py) |
| 2914 | Minimum Number of Changes to Make Binary String Beautiful | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-number-of-changes-to-make-binary-string-beautiful/) | [python](leetcode/medium/2914.%20Minimum%20Number%20of%20Changes%20to%20Make%20Binary%20String%20Beautiful.py) |
| 2943 | Maximize Area of Square Hole in Grid | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximize-area-of-square-hole-in-grid/) | [python](leetcode/medium/2943.%20Maximize%20Area%20of%20Square%20Hole%20in%20Grid.py) |
| 2948 | Make Lexicographically Smallest Array by Swapping Elements | O(n log n) | O(n) | [leetcode.com](https://leetcode.com/problems/make-lexicographically-smallest-array-by-swapping-elements/) | [python](leetcode/medium/2948.%20Make%20Lexicographically%20Smallest%20Array%20by%20Swapping%20Elements.py) |
| 2958 | Length of Longest Subarray With at Most K Frequency | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/length-of-longest-subarray-with-at-most-k-frequency/) | [python](leetcode/medium/2958.%20Length%20of%20Longest%20Subarray%20With%20at%20Most%20K%20Frequency.py) |
| 2962 | Count Subarrays Where Max Element Appears at Least K Times | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/count-subarrays-where-max-element-appears-at-least-k-times/) | [python](leetcode/medium/2962.%20Count%20Subarrays%20Where%20Max%20Element%20Appears%20at%20Least%20K%20Times.py) |
| 2970 | Count the Number of Incremovable Subarrays I | O(n*n) | O(n*n) | [leetcode.com](https://leetcode.com/problems/count-the-number-of-incremovable-subarrays-i/) | [python](leetcode/medium/2970.%20Count%20the%20Number%20of%20Incremovable%20Subarrays%20I.py) |
| 2975 | Maximum Square Area by Removing Fences From a Field | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-square-area-by-removing-fences-from-a-field) | [python](leetcode/medium/2975.%20Maximum%20Square%20Area%20by%20Removing%20Fences%20From%20a%20Field.py) |
| 3016 | Minimum Number of Pushes to Type Word II | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/minimum-number-of-pushes-to-type-word-ii/) | [python](leetcode/medium/3016.%20Minimum%20Number%20of%20Pushes%20to%20Type%20Word%20II.py) |
| 3025 | Find the Number of Ways to Place People I | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/find-the-number-of-ways-to-place-people-i/) | [python](leetcode/medium/3025.%20Find%20the%20Number%20of%20Ways%20to%20Place%20People%20I.py) |
| 3043 | Find the Length of the Longest Common Prefix | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/find-the-length-of-the-longest-common-prefix/) | [python](leetcode/medium/3043.%20Find%20the%20Length%20of%20the%20Longest%20Common%20Prefix.py) |
| 3047 | Find the Largest Area of Square Inside Two Rectangles | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/find-the-largest-area-of-square-inside-two-rectangles/) | [python](leetcode/medium/3047.%20Find%20the%20Largest%20Area%20of%20Square%20Inside%20Two%20Rectangles.py) |
| 3070 | Count Submatrices with Top-Left Element and Sum Less Than k | O(n*m) | O(1) | [leetcode.com](https://leetcode.com/problems/count-submatrices-with-top-left-element-and-sum-less-than-k/) | [python](leetcode/medium/3070.%20Count%20Submatrices%20with%20Top-Left%20Element%20and%20Sum%20Less%20Than%20k.py) |
| 3075 | Maximize Happiness of Selected Children | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximize-happiness-of-selected-children/) | [python](leetcode/medium/3075.%20Maximize%20Happiness%20of%20Selected%20Children.py) |
| 3100 | Water Bottles II | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/water-bottles-ii/) | [python](leetcode/medium/3100.%20Water%20Bottles%20II.py) |
| 3121 | Count the Number of Special Characters II | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/count-the-number-of-special-characters-ii/) | [python](leetcode/medium/3121.%20Count%20the%20Number%20of%20Special%20Characters%20II.py) |
| 3147 | Taking Maximum Energy From the Mystic Dungeon | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/taking-maximum-energy-from-the-mystic-dungeon/) | [python](leetcode/medium/3147.%20Taking%20Maximum%20Energy%20From%20the%20Mystic%20Dungeon.py) |
| 3163 | String Compression III | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/string-compression-iii/) | [python](leetcode/medium/3163.%20String%20Compression%20III.py) |
| 3186 | Maximum Total Damage With Spell Casting | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-total-damage-with-spell-casting/) | [python](leetcode/medium/3186.%20Maximum%20Total%20Damage%20With%20Spell%20Casting.py) |
| 3217 | Delete Nodes From LinkedList Present in Array | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/delete-nodes-from-linked-list-present-in-array) | [python](leetcode/medium/3217.%20Delete%20Nodes%20From%20LinkedList%20Present%20in%20Array.py) |
| 3227 | Vowels Game in a String | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/vowels-game-in-a-string/) | [python](leetcode/medium/3227.%20Vowels%20Game%20in%20a%20String.py) |
| 3228 | Maximum Number of Operations to Move Ones to the End | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-number-of-operations-to-move-ones-to-the-end) | [python](leetcode/medium/3228.%20Maximum%20Number%20of%20Operations%20to%20Move%20Ones%20to%20the%20End.py) |
| 3286 | Find a Safe Walk Through a Grid | O(n * m) | O(n * m) | [leetcode.com](https://leetcode.com/problems/find-a-safe-walk-through-a-grid/) | [python](leetcode/medium/3286.%20Find%20a%20Safe%20Walk%20Through%20a%20Grid.py) |
| 3310 | Remove Methods From Project | O(n^2) | O(n) | [leetcode.com](https://leetcode.com/problems/remove-methods-from-project/) | [python](leetcode/medium/3310.%20Remove%20Methods%20From%20Project.py) |
| 3346 | Maximum Frequency of an Element After Performing Operations I | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-frequency-of-an-element-after-performing-operations-i/) | [python](leetcode/medium/3346.%20Maximum%20Frequency%20of%20an%20Element%20After%20Performing%20Operations%20I.py) |
| 3350 | Adjacent Increasing Subarrays Detection II | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/adjacent-increasing-subarrays-detection-ii/) | [python](leetcode/medium/3350.%20Adjacent%20Increasing%20Subarrays%20Detection%20II.py) |
| 3381 | Maximum Subarray Sum With Length Divisible by K | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-subarray-sum-with-length-divisible-by-k/) | [python](leetcode/medium/3381.%20Maximum%20Subarray%20Sum%20With%20Length%20Divisible%20by%20K.py) |
| 3397 | Maximum Number of Distinct Elements After Operations | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-number-of-distinct-elements-after-operations/) | [python](leetcode/medium/3397.%20Maximum%20Number%20of%20Distinct%20Elements%20After%20Operations.py) |
| 3408 | Design Task Manager | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/design-task-manager/) | [python](leetcode/medium/3408.%20Design%20Task%20Manager.py) |
| 3418 | Maximum Amount of Money Robot Can Earn | O(n * m) | O(n * m) | [leetcode.com](https://leetcode.com/problems/maximum-amount-of-money-robot-can-earn/) | [python](leetcode/medium/3418.%20Maximum%20Amount%20of%20Money%20Robot%20Can%20Earn.py) |
| 3433 | Count Mentions Per User | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/count-mentions-per-user/) | [python](leetcode/medium/3433.%20Count%20Mentions%20Per%20User.py) |
| 3453 | Separate Squares I | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/separate-squares-i/) | [python](leetcode/medium/3453.%20Separate%20Squares%20I.py) |
| 3484 | Design Spreadsheet | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/design-spreadsheet/) | [python](leetcode/medium/3484.%20Design%20Spreadsheet.py) |
| 3488 | Closest Equal Element Queries | O(n log m) | O(m) | [leetcode.com](https://leetcode.com/problems/closest-equal-element-queries/) | [python](leetcode/medium/3488.%20Closest%20Equal%20Element%20Queries.py) |
| 3494 | Find the Minimum Amount of Time to Brew Potions | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/find-the-minimum-amount-of-time-to-brew-potions/) | [python](leetcode/medium/3494.%20Find%20the%20Minimum%20Amount%20of%20Time%20to%20Brew%20Potions.py) |
| 3513 | Number of Unique XOR Triplets I | O(1) | O(1) | [leetcode.com](https://leetcode.com/problems/number-of-unique-xor-triplets-i/) | [python](leetcode/medium/3513.%20Number%20of%20Unique%20XOR%20Triplets%20I.py) |
| 3517 | Smallest Palindromic Rearrangement I | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/smallest-palindromic-rearrangement-i/) | [python](leetcode/medium/3517.%20Smallest%20Palindromic%20Rearrangement%20I.py) |
| 3531 | Count Covered Buildings | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/count-covered-buildings/) | [python](leetcode/medium/3531.%20Count%20Covered%20Buildings.py) |
| 3532 | Path Existence Queries in a Graph I | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/path-existence-queries-in-a-graph-i/) | [python](leetcode/medium/3532.%20Path%20Existence%20Queries%20in%20a%20Graph%20I.py) |
| 3542 | Minimum Operations to Convert All Elements to Zero | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-operations-to-convert-all-elements-to-zero) | [python](leetcode/medium/3542.%20Minimum%20Operations%20to%20Convert%20All%20Elements%20to%20Zero.py) |
| 3546 | Equal Sum Grid Partition I | O(n*m) | O(1) | [leetcode.com](https://leetcode.com/problems/equal-sum-grid-partition-i/) | [python](leetcode/medium/3546.%20Equal%20Sum%20Grid%20Partition%20I.py) |
| 3561 | Resulting String After Adjacent Removals | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/resulting-string-after-adjacent-removals/) | [python](leetcode/medium/3561.%20Resulting%20String%20After%20Adjacent%20Removals.py) |
| 3577 | Count the Number of Computer Unlocking Permutations | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/count-the-number-of-computer-unlocking-permutations/) | [python](leetcode/medium/3577.%20Count%20the%20Number%20of%20Computer%20Unlocking%20Permutations.py) |
| 3578 | Count Partitions With Max-Min Difference at Most K | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/count-partitions-with-max-min-difference-at-most-k) | [python](leetcode/medium/3578.%20Count%20Partitions%20With%20Max-Min%20Difference%20at%20Most%20K.py) |
| 3612 | Process String with Special Operations I | O(2^n) | O(2^n) | [leetcode.com](https://leetcode.com/problems/process-string-with-special-operations-i/) | [python](leetcode/medium/3612.%20Process%20String%20with%20Special%20Operations%20I.py) |
| 3619 | Count Islands With Total Value Divisible by K | O(n*m) | O(n*m) | [leetcode.com](https://leetcode.com/problems/count-islands-with-total-value-divisible-by-k) | [python](leetcode/medium/3619.%20Count%20Islands%20With%20Total%20Value%20Divisible%20by%20K.py) |
| 3634 | Minimum Removals to Balance Array | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-removals-to-balance-array/) | [python](leetcode/medium/3634.%20Minimum%20Removals%20to%20Balance%20Array.py) |
| 3635 | Earliest Finish Time for Land and Water Rides II | O(n+m) | O(1) | [leetcode.com](https://leetcode.com/problems/earliest-finish-time-for-land-and-water-rides-ii/) | [python](leetcode/medium/3635.%20Earliest%20Finish%20Time%20for%20Land%20and%20Water%20Rides%20II.py) |
| 3650 | Minimum Cost Path with Edge Reversals | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/minimum-cost-path-with-edge-reversals/) | [python](leetcode/medium/3650.%20Minimum%20Cost%20Path%20with%20Edge%20Reversals.py) |
| 3652 | Best Time to Buy and Sell Stock using Strategy | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-using-strategy/) | [python](leetcode/medium/3652.%20Best%20Time%20to%20Buy%20and%20Sell%20Stock%20using%20Strategy.py) |
| 3653 | XOR After Range Multiplication Queries I | O(n*n*m) | O(n) | [leetcode.com](https://leetcode.com/problems/xor-after-range-multiplication-queries-i) | [python](leetcode/medium/3653.%20XOR%20After%20Range%20Multiplication%20Queries%20I.py) |
| 3689 | Maximum Total Subarray Value I | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-total-subarray-value-i/) | [python](leetcode/medium/3689.%20Maximum%20Total%20Subarray%20Value%20I.py) |
| 3702 | Longest Subsequence With Non-Zero Bitwise XOR | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/longest-subsequence-with-non-zero-bitwise-xor/) | [python](leetcode/medium/3702.%20Longest%20Subsequence%20With%20Non-Zero%20Bitwise%20XOR.py) |
| 3713 | Longest Balanced Substring I | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/longest-balanced-substring-i/) | [python](leetcode/medium/3713.%20Longest%20Balanced%20Substring%20I.py) |
| 3714 | Longest Balanced Substring II | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/longest-balanced-substring-ii/) | [python](leetcode/medium/3714.%20Longest%20Balanced%20Substring%20II.py) |
| 3719 | Longest Balanced Subarray I | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/longest-balanced-subarray-i/) | [python](leetcode/medium/3719.%20Longest%20Balanced%20Subarray%20I.py) |
| 3727 | Maximum Alternating Sum of Squares | O(n log n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-alternating-sum-of-squares) | [python](leetcode/medium/3727.%20Maximum%20Alternating%20Sum%20of%20Squares.py) |
| 3741 | Minimum Distance Between Three Equal Elements II | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/minimum-distance-between-three-equal-elements-ii/) | [python](leetcode/medium/3741.%20Minimum%20Distance%20Between%20Three%20Equal%20Elements%20II.py) |
| 3751 | Total Waviness of Numbers in Range I | O(n) | O(log n) | [leetcode.com](https://leetcode.com/problems/total-waviness-of-numbers-in-range-i/) | [python](leetcode/medium/3751.%20Total%20Waviness%20of%20Numbers%20in%20Range%20I.py) |
| 3760 | Maximum Substrings With Distinct Start | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/maximum-substrings-with-distinct-start/) | [python](leetcode/medium/3760.%20Maximum%20Substrings%20With%20Distinct%20Start.py) |
| 3761 | Minimum Absolute Distance Between Mirror Pairs | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/minimum-absolute-distance-between-mirror-pairs/) | [python](leetcode/medium/3761.%20Minimum%20Absolute%20Distance%20Between%20Mirror%20Pairs.py) |
| 3788 | Maximum Score of a Split | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/maximum-score-of-a-split) | [python](leetcode/medium/3788.%20Maximum%20Score%20of%20a%20Split.py) |
| 3867 | Sum of GCD of Formed Pairs | O(n log n) | O(n) | [leetcode.com](https://leetcode.com/problems/sum-of-gcd-of-formed-pairs/) | [python](leetcode/medium/3867.%20Sum%20of%20GCD%20of%20Formed%20Pairs.py) |
| 3876 | Construct Uniform Parity Array II | O(n) | O(1) | [leetcode.com](https://leetcode.com/problems/construct-uniform-parity-array-ii/) | [python](leetcode/medium/3876.%20Construct%20Uniform%20Parity%20Array%20II.py) |
| 3904 | Smallest Stable Index II | O(n) | O(n) | [leetcode.com](https://leetcode.com/problems/smallest-stable-index-ii/) | [python](leetcode/medium/3904.%20Smallest%20Stable%20Index%20II.py) |

## Generating the README

The following outlines the steps to generate the `README.md` file using the automated system.

### Prerequisites

- Clone this repository
- Ensure that [uv](https://docs.astral.sh/uv/) is installed on your system

### Using Just

#### 1. Generate README

```bash
just generate
```

This runs the generator script to produce the `README.md` and `CHANGES.md` files.

#### 2. Cleanup

```bash
just destroy
```

This removes the virtual environment.

