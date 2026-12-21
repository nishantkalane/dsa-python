class Solution:
    def solve(self,string_1):
        left = 0
        right = len(string_1) - 1
        while left < right:
            string_1[left], string_1[right] = string_1[right], string_1[left]
            left += 1
            right -= 1
        result = "".join(string_1)
        return result
    # TC : O(n) , SC : (1)
if __name__ == "__main__":
    sol = Solution()
    input_string = "nishant"
    input_string_1 = list(input_string)
    print(sol.solve(input_string_1))