class Solution:
    def solve(self,arr):

        for i in range(len(arr)-1):
            if arr[i+1] < arr[i]:
                return False
        return True

if __name__ == "__main__":
    sol = Solution()
    array = [3,8,5,6]
    print(sol.solve(array))

# TC = O(n)
#SC = O(1)
