class Solution:
    def solve(self, arr):
        odd_count = 0
        for num in arr:
            if num % 2 != 0:
                odd_count +=1
        return odd_count

if __name__ == "__main__":
    sol = Solution()
    arr = [ 1,0,4,5,6,3,2,4,-2]
    print(sol.solve(arr))

#TC = O(n)
#SC = O (1)
