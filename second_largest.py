list=[1,4,3,2,5,7,8,6]
largest_no=list[0]
second_largest=0
for i in list:
    if i>largest_no:
        second_largest=largest_no
        largest_no=i

print(second_largest)