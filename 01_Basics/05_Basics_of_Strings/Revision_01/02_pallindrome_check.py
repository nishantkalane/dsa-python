class Solution:
    def solve(self, str):
        left = 0
        right = len(str) - 1
        while left < right:
            if str[left] != str[right]:
                return False
            left +=1
            right -=1
        return True
# TC = O(n) SC = O(1)
if __name__ == "__main__":
    sol = Solution()
    string_1 = "anra"
    print(sol.solve(string_1))