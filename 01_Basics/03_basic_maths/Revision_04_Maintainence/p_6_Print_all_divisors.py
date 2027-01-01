class Solution:
    def solve(self,n):
        arr = []
        i=1
        while i*i <=n:
            if n % i ==0:
                arr.append(i)
                if n//i != i:
                    arr.append(n//i)
            i +=1
        arr = sorted(arr)
        return arr

if __name__ == "__main__":
    sol = Solution()
    number = 36
    print(sol.solve(number))