my_list = [1,2,3,2,1]
copy_list = my_list.copy()
copy_list.reverse()
if my_list == copy_list:
    print("The list contains a palindrome")
else:
    print("The list is not a palindrome")