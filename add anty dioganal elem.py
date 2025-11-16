m = [[1,2,3],[4,5,6],[7,8,9]]
Sum = 0
for ind1 in range (len(m)):
    for ind2 in range (len(m[0])):
        if ind1 + ind2 == len(m)-1:
            Sum += m[ind1][ind2]
           

print(Sum)