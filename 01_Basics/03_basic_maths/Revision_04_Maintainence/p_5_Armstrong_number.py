class Solution:
    def solve(self,n):
        dup = n
        am_no = 0
        total_len = len(str(n))
        while n > 0:
            last_digit = n % 10
            am_no += last_digit**total_len
            n = n // 10
        if dup == am_no:
            return True
        else:
            return False

if __name__ == "__main__":
    sol = Solution()
    number = 1634
    print(sol.solve(number))