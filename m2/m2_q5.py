names = ['鈴木太郎','田中花子']     # 2人の名前をリストに格納する
print(names[-2])     # リストの後ろから2番目の名前を表示する


list_a = [12, 9, 13, 3, 7, 10]       # 年齢計算に使う数値リスト
list_b = []          # 計算結果を格納するリスト
for i in list_a:     # list_aの各要素を順に処理する
    list_b.append(int(i / 2 + 4))    # iを計算して整数としてlist_bに追加する
print(f'私は{list_b[4]}歳です。')    # list_bの5番目の値を年齢として表示する


month = 0                      # 月の合計を初期化する
for i in list_a[-4:-2]:        # list_aの後ろから4番目から3番目までを処理する
    month += int(i / 2)        # iを半分にして月の合計に加える
day = (list_a[2] + 30) // 2    # 13と30を使って日の値を計算する
print(f'{names[1]}の誕生日:{month}月{day}日')       # 田中花子の誕生日を表示する


list_c = []                   # 偶数列から選んだ値を格納するリスト
for i in range(0, 12, 2):     # 0から10までの偶数を処理する
    if i % 3 == 2:            # iを3で割った余りが2か判定する
        list_c.pop()          # リストの末尾を1つ削除する
    else:
        list_c.append(i)      # リストの末尾にiを追加する
print(f'{names[-1][-2:]}の誕生日:{list_c[0]}月{list_c[1]}日')    # 名前の末尾2文字と誕生日を表示する



names.append(names[1][0:2] + names[0][2:])       # 花子と太郎を組み合わせた名前を追加する
names += ['','']     # 空文字を2つリストに追加する
total = 0            # 合計を0で初期化する
for s in names:      # namesの各要素を順に処理する
    if s.startswith(''):         # すべての文字列が空文字から始まるか判定する
        total += 1               # 判定に一致したため合計に1を加える
    elif s.find('') > 0:         # 空文字の位置が0より大きいか判定する
        total += s.find('')      # 空文字を探した位置を合計に加える
    elif len(s) > 4:             # 文字列の長さが4より大きいか判定する
        total +=len(s)           # 文字列の長さを合計に加える

print(total)     # 最終的な合計を表示する