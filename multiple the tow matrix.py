m1=[[1,2,3],[4,5,6],[7,8,9]]
m2=[[1,2,1],[1,4,4],[0,8,1]] 
m=[]
if len(m1)>0 and len(m2)>0 and len(m1[0])==len(m2[0])  :
    for ind1 in range(len(m1)):
        line=[]
        for ind2 in range(len(m2[0])):
            mul=0
            for ind3 in range(len(m2)):
                mul += (m1[ind1][ind3] * m2[ind3][ind2])
            line.append(mul)
        m.append(line)
    print(m)
else:
    print('not posible')

