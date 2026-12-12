
"""
Section: 07_Arrays (or 03_Basics_of_Array)
Problem:
Largest Element in an Array
Given an array of integers, find and return the largest element present in the array.
Input: arr = [1, 3, 5, 23, 7, 8, 36, 4, 4]
Output: 36

Platform:
Striver A2Z Sheet

Topic:
Arrays

Pattern:
Array Traversal & Basics

Difficulty:
Easy

Approach:
- Brute Force: Sort the array in ascending order and return the last element (arr[n - 1]). Takes O(N log N) time.
- Optimal (Single-Pass Scan):
  1. Check if the array is empty (`if not arr:`); if so, return None to avoid an IndexError.
  2. Initialize a variable `largest` with the first element (`arr[0]`).
  3. Traverse through each element `num` in the array and update `largest = num` whenever `num > largest`.
  4. Return `largest` after the loop finishes.

Time Complexity:
- O(N), each element in the array of size N is inspected once during a single linear pass.

Space Complexity:
- O(1), only a single variable (`largest`) is used regardless of input size.

Date Solved:
- 12-Dec-2026

Mistake:
- None (cleanly handled the empty-array edge case `if not arr:` before indexing `arr[0]`).
- just __name__ doesn't have ""

Key Takeaway:
- Always initialize `largest` with `arr[0]` (or `-float('inf')`) rather than `0` so the logic works accurately even when all elements in the array are negative.
"""

# Optimal Approach
class Solution:
    def solve(self, arr):
        if not arr:
            return None
        largest = arr[0]
        for num in arr:
            if num > largest:
                largest = num
        return largest


if __name__ == "__main__":
    sol = Solution()
    array = [1, 3, 5, 23, 7, 8, 36, 4, 4]
    result = sol.solve(array)
    print(result)
class Solution:
    def solve(self,arr):
        if not arr:
            return None
        largest = arr[0]
        for num in arr:
            if num > largest:
                largest = num
        return largest

if __name__ == "__main__" :
    sol = Solution()
    array = [1,3,5,23,7,8,36,4,4]
    result=sol.solve(array)
    print(result)