class Solution:
    def solve(self,str1,str2):
        if len(str1) != len(str2):
            return False
        frequency_1 = {}
        frequency_2 = {}
        for ch in str1:
            if ch in frequency_1:
                frequency_1[ch] += 1
            else:
                frequency_1[ch] = 1
        for ch in str2:
            if ch in frequency_2:
                frequency_2[ch] += 1
            else:
                frequency_2[ch] = 1
        if frequency_1 == frequency_2:
            return True
        return False


if __name__ == "__main__":
    sol = Solution()
    string_1 = "anam"
    string_2 = "mnaa"
    print(sol.solve(string_1,string_2))