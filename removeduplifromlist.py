my_list = [4, 2, 4, 1, 2]
unique_list = list(set(my_list))
print(unique_list)

my_list = [4, 2, 4, 1, 2]
unique_list = list(dict.fromkeys(my_list))
print(unique_list)
