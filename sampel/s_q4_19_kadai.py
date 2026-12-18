"""
== 演算子：2つの変数の値や内容が等しいかを比較する。
is 演算子：2つの変数が同じオブジェクトを参照しているかを比較する。
None ：値が存在しないことを表すPythonの特別な値。
"""

list_a = [1, 2, 3]
list_b = [1, 2, 3]
list_c = list_a

print(list_a == list_b)
print(list_a is list_b)

print(list_a == list_c)
print(list_a is list_c)

# None との比較
x = None
y = 10

print(x is None)
print(x is not None)

print(y is None)
print(y is not None)
