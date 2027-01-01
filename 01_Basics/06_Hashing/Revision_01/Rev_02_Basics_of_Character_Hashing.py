s = "aabedcfghhgdfagtlkjrshtoeuAFHGSUIJR2734890i"
check_times = int( input("How many times you want to check the character count? : "))

hashing = [0]*256

for i in range(len(s)):
    num = ord(s[i])
    hashing[num] +=1
while check_times !=0:
    char = input("Which character you want to check ? ")
    num = ord(char)
    print(hashing[num])
    check_times -=1

