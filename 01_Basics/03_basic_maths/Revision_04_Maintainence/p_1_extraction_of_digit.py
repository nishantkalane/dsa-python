class Solution():
    def solve(self,n):
        while n !=0:
            last_digit = n % 10
            print(last_digit)
            n //=10
# TC = log(n) removes one digit at a time
# SC = O(1)
if __name__ == "__main__":
    sol = Solution()
    input_no = 12543
    sol.solve(input_no)