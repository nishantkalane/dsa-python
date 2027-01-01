class Solution:
    def solve(self, n ):
        count = 0
        i = 1
        while i*i<n:
            if n % i == 0 :
                count +=1
                if n/i != i:
                    count +=1
            i +=1
        if count == 2:
            return True
        return False

if __name__ == "__main__":
    sol = Solution()
    num = 30
    print(sol.solve(num))