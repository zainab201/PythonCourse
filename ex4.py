file = open("ex4.txt", "r")
text = file.read().lower()
file.close()
rus_al = "абвгдеёжзийклмнопрстуфхцчшщыъьэюя"
key = "ггддабгдушаргучразхлджвшрмнукецйп"
res = ""
for i in range(len(text)):
    q = 0
    p = 0
    for j in range(33):
        if text[i] == rus_al[j]:
            q = j
        if key[i] == rus_al[j]:
            p = j
    total = (q+p)%33
    res += rus_al[total]
print(res)