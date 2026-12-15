class Solution:
    def solve(self,array):
        total = 0
        for i in range(len(array)):
            total += array[i]
        return total

if __name__ == "__main__":
    solution = Solution()

    # Test your solution
    arr = [1,2,3,4,5]
    result=solution.solve(arr)
    print(result)

#TC O(n)
#SC O(n)
