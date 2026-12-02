dic = {}

with open("input.txt") as f:
  data = f.read()
  #print(data)
  for line in data.splitlines():
    dic[line] = dic.get(line, 0) + 1
#print(dic)
sorted_dic = dict(sorted(dic.items(), key=lambda item: item[1], reverse=False))
print(sorted_dic)
