#7. Count even and odd numbers in an array.

list=[1,2,3,4,5,67,7,8]
postive_count=0
negative_count=0
for i in list:
    if i%2==0:
        postive_count+=1
    else:
        negative_count+=1
        
print("There are",postive_count,"Even Numbers in the array and",negative_count,"Odd Numbers in the array")
