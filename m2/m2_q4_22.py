list_a = ['Yokohama', 'Osaka', 'Nagoya', 'Sapporo', 'Fukuoka']
list_b = []
list_c = []
list_d = []
for name in list_a:
    if len(name) > 6: #文字数が6文字より多い場合
        list_b.append(name)
    elif name.count('a') > 1: #文字数が6文字以下で、'a'の数が1より多い場合
        list_c.append(name)
    else: #文字数が6文字以下で、'a'の数が1以下の場合
        list_d.append(name)
print(list_b)
print(list_c)
print(list_d)

"""
list_a = ['Yokohama', 'Osaka', 'Nagoya', 'Sapporo', 'Fukuoka']
Yokohama: 8文字なので、list_bに追加
Osaka: 5文字なので、list_dに追加
Nagoya: 6文字なので、list_dに追加
Sapporo: 7文字なので、list_bに追加
Fukuoka: 7文字なので、list_bに追加
list_b = ['Yokohama', 'Sapporo', 'Fukuoka']
Osaka: 'a'は1つなので、list_dに追加
Nagoya: 'a'は1つなので、list_dに追加
list_b = ['Yokohama', 'Sapporo', 'Fukuoka']
list_c = ['Osaka', 'Nagoya']
list_d = []
"""