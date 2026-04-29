my_dict = {"a": 10, "b": 25, "c": 15}

max_key = max(my_dict, key=my_dict.get)

print("Key with maximum value:", max_key)
