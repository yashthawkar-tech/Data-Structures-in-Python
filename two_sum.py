list = [2,1,3,5,4,3,2]
target=4
for i in range(len(list)):
    for j in range(i+1,len(list)):
        if list[i]+list[j]==target:
            print(i,j)