#
# class Solution():
#     def solve(self, n):
#         string_inp = str(n)
#         left = 0
#         right = len(string_inp)-1
#         while left < right:
#             if string_inp[left] != string_inp[right]:
#
#                 return False
#             left += 1
#             right -= 1
#
#         return True
#
# if __name__ == "__main__":
#     sol = Solution()
#     input_no = 12332
#     result= sol.solve(input_no)
#     print(result)
# TC,SC = O(log(n))
class Solution:
    def solve(self,n):
        dup =n
        rev_no = 0
        while n > 0:
            last_digit = n % 10
            rev_no = rev_no*10 +last_digit
            n //=10
        if dup == rev_no:
            return True
        return False

if __name__ == "__main__":
    solution = Solution()

    # Test your solution
    inp=121
    print(solution.solve(inp))


