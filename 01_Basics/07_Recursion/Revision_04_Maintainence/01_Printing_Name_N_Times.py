
class Solution:
    def solve(self,i,nam,n):
        if i==n:
            return
        print(nam)
        self.solve(i+1,nam,n)
if __name__ == "__main__":
    sol = Solution()
    input_no = 4
    name="Nishant"
    sol.solve(0,name,input_no)

#TC = O(n)
#SC = O(n)
