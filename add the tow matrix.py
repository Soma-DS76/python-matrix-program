m1=[[1,2,3],[4,5,6],[7,8,9]]
m2=[[11,12,13],[14,15,16],[17,18,19]] 
if len(m1)==len(m2)and len(m1[0])==len(m2[0]) and len(m1)>0 and len(m2)>0:
    m=[]
    for ind1 in range(len(m1)):
        line=[]
        for ind2 in range(len(m2[0])):
            line.append(m1[ind1][ind2]+m2[ind1][ind2])

        m.append(line)
    print(m)