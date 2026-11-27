list=[1,4,3,2,1,7,8,6]
smallest=list[0]
second_smallest=None
for i in list:
    if i <smallest:
        second_smallest=smallest
        smallest=i
    elif i>smallest and (second_smallest is None or i<second_smallest):
        second_smallest=i
print(second_smallest)

