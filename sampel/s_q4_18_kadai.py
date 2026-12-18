text = "I like cats."
new_text = text.replace("cats", "dogs")

print(text)
print(new_text)
"""
replace() メソッド
文字列の中にある指定した文字を、別の文字列に置き換えるメソッド。
文字列.replace("置き換え前", "置き換え後")
"""

text = "Python programming"

print(text.startswith("Python"))
print(text.startswith("Java"))
"""
startswith() メソッド
文字列が指定した文字や文字列で始まっているかを判定するメソッド。
文字列.startswith("判定する文字")
"""