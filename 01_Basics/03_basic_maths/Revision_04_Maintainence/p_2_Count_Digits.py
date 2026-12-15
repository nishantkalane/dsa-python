class Solution():
    def solve(self,n):
        count_digit = 0
        while n > 0:
            count_digit +=1
            n //= 10
        return count_digit


if __name__ == "__main__":
    sol = Solution()
    input_no = -12543
    result= sol.solve(input_no)
    print(result)