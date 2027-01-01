
array = [1,2,4,5,6,7,8,3,2,1,4,4]
ask_no = int(input("Enter a number of times you want to check hashing: "))

hash = [0]*(max(array)+1)
for i in range(len(array)):
    hash[array[i]] +=1
while ask_no != 0:
    check_number = int(input("Which number's number count you want to see? : "))
    print(hash[check_number])
    ask_no -= 1
