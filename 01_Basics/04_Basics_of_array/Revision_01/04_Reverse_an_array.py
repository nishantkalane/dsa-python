class Solution:
    def solve(self,arr):
        l= 0
        r = len(arr)-1
        while l < r:
            arr[l], arr[r] = arr[r], arr[l]
            l +=1
            r -=1
        return arr
if __name__ == "__main__":
    sol = Solution()
    array = [3,4,9,2,3,1,5,6]
    print(sol.solve(array))
#TC  = O(n)
#SC = O (1)
