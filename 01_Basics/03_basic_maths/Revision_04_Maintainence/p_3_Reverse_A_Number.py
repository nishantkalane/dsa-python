class Solution():
    def solve(self,n):
        rev_no = 0
        while n != 0:
            last_digit = n % 10
            rev_no = (rev_no*10) + last_digit
            n //=10
        return rev_no
#TC = O(log n)
#SC = O(1)

if __name__ == "__main__":
    sol = Solution()
    input_no = 12543
    result= sol.solve(input_no)
    print(result)