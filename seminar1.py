file = open("text.txt", "r")
text = file.read()
file2 = open("text2.txt", "r")
text2 = file2.read()
couples = [text[i] + text[i+1] for i in range(len(text) - 1)]
count_fr = {}
for i in couples:
    if i in count_fr:
      count_fr[i]+=1
    else:
      count_fr[i] = 1
fr = {i: count_fr[i]/len(couples) for i in count_fr}
couples2 = [text2[i] + text2[i+1] for i in range(len(text2) - 1)]
count_fr2 = {}
for i in couples2:
    if i in count_fr2:
      count_fr2[i]+=1
    else:
      count_fr2[i] = 1
fr2 = {i: count_fr2[i]/len(couples2) for i in count_fr2}
all_couples = [i for i in fr]+[i for i in fr2 if i not in fr]
diff = [abs((fr[i] if i in fr else 0) - (fr2[i] if i in fr2 else 0)) for i in all_couples]
print(max(diff))