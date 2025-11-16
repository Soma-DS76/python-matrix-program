row = int(input('enter the no_of rows:'))
col = int(input('enter the no_of cols:'))
m=[]
for r in range(row):
    line = []
    for c in range(col):
        ele = int(input('enter the ele:'))
        line.append(ele)

    m.append(line)

print(m)

# row = int(input('enter the no_of rows:'))
# col = int(input('enter the no_of cols:'))
# m=[[int(input('enter the ele:')) for c in range(col)]for r in range(row)]
# print(m)