class Solution():
    def solve(self,n):
        for i in range(n):
            for j in range(i+1):
                print("*",end=" ")
            print()

if __name__ == "__main__":
    sol = Solution()
    input_no = 5
    sol.solve(input_no)
# TC = O(n2)
# SC = O(1)