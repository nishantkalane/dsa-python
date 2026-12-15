class Solution:
    def solve(self,i,n):
        if i <=0:
            return
        print(i)
        self.solve(i-1,n)
if __name__ == "__main__":
    solution = Solution()

    # Test your solution
    inp=4
    solution.solve(inp,inp)
#TC O(n)
#SC O(n)