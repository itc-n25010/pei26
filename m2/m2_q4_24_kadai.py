def func(a, b):
    if a ** b <= 64:
        return 1
    else:
        return 0

x = func(4, 3)
y = func(3, 4)
z = [bool(x), bool(y)]
print(z)

"""
func(4, 3)は、4の3乗が64以下なので1を返す
func(3, 4)は、3の4乗が64より大きいので0を返す
z = [bool(1), bool(0)]なので、[True, False]が出力される
"""