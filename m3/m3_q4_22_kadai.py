list_a = [1, 2, 3]
list_b = [1, 2, 3]

print(list_a is list_b) # 同じファイルか
print(list_a == list_b) # 同じ内容か

list_c = list_a

print(list_a is list_c) # 同じファイルか
print(list_a == list_c) # 同じ内容か
