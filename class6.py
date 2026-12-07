total = {'男':[0,0],'女':[0,0]}
with open(r"C:\Users\王嘉阳\Desktop\新建文件夹 (2)\names.txt",'r',encoding='utf-8') as f:
    for line in f:
        parts = line.split()
        name,gender = parts[0],parts[1]
        total[gender][1] += 1
        if '胜' in name:
            total[gender][0]+=1
for gender in ('男','女'):
    a,b = total[gender]
    print(gender,a/b)