class Solution():
    def solve(self,n):
        for i in range(n):
            for j in range(n):
                print("*",end=" ")
            print()

if __name__ == "__main__":
    sol = Solution()
    intinp = 3
    sol.solve(intinp)

# TC = O(n2)
# SC = O(1)