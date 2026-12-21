class Solution:
    def solve(self,str):
        left = 0
        right = len(str)-1
        while right != left:
            if int(str[right]) % 2 != 0:
                final = str[:right+1]
                return final.lstrip("0")
            right -=1
        return None
# TC = O(n) SC = O (n)
if __name__ == "__main__":
    stri = "000123456"
    sol = Solution()
    print(sol.solve(stri))
