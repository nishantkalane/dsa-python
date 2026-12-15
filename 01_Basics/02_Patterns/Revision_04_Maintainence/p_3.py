class Solution():
    def solve(self,n):
        for i in range(n):
            p=1
            for j in range(i+1):
                print(p,end = " ")
                p +=1
            print()

if __name__ == "__main__":
    sol = Solution()
    input_no = int(input("Enter a number: "))
    sol.solve(input_no)

# TC = O(n2)
# SC = O(1)