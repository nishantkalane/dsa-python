#
# #10
# def reverse(arr,left,right):
#     while left<right:
#         arr[left], arr[right] = arr[right], arr[left]
#
#         left +=1
#         right -=1
#
# def rotate_right(arr,k):
#     n =len(arr)
#     if n == 0:
#         return arr
#     k = k % n
#     reverse(arr, 0,n-1)
#     reverse(arr,0,k-1)
#     reverse(arr,k,n-1)
#
#     return arr
#
#
# # 8
# def long_con(arr):
#     nums=  set(arr)
#     longest = 0
#     for num in nums:
#         if num-1 not in nums:
#             current = num
#             count = 1
#
#             while current + 1 in nums:
#                 current +=1
#                 count += 1
#             longest = max(longest,count)
#     return longest
#
#
# #6 find duplicates
# def dup(arr):
#     seen = set()
#     duplicates  = set()
#
#     for num in arr:
#
#         if num in seen:
#             duplicates.add(num)
#         else:
# #             seen.add(num)
# #     return list(duplicates)
#
# arr=[1,2,4,6,5,7]
# print(rotate_right(arr,2))
# print(long_con(arr))


def solve(st):
    seen = set()
    left = 0
    max_length = 0
    result = []
    result_set = set()


    for right in range(len(st)):

        while st[right] in seen:
            seen.remove(s[left])
            left+=1

        seen.add(st[right])
        current_length = right - left +1

        if current_length > max_length:
            max_length = current_length
            result = st[left:right+1]
            result_set = set(result)
        elif current_length == max_length:
            subs_string = st[left:right+1]
            if subs_string not in result_set:
                result.append(subs_string)
                result_set.add(subs_string)

    return result



s= "abcabcbb"
print(solve(s))









# def solve(arr):
#     if not arr:
#         return None
#     #boyer more voting algorithm
#     candidate =None
#     count = 0
#     for num in arr:
#         if count == 0:
#             candidate =num
#         if num == candidate:
#             count += 1
#         else:
#             count -=1
#     if arr.count(candidate) > len(arr) // 2:
#         return candidate
#     return None
#
# #
# # array = [1, 1,1,2,1,1,2,1]
# # result = solve(array)
# print(result)

#TC = O