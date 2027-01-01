class Solution:
    def solve(self,num):

        rev = 0
        while num > 0:
            last_digit = num % 10
            rev = (rev*10) + last_digit
            num = num // 10
        print(rev)

if __name__ == "__main__":
    sol = Solution()
    number = 7789
    sol.solve(number)