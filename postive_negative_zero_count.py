#8. Count positive, negative and zero elements.

list=[-1,2,4,0,9,7,0,-3]
postive_count=0
negative_count=0
zero_count=0
for i in list:
    if i>0:
        postive_count+=1
    elif i<0:
        negative_count+=1
    elif i==0:
        zero_count+=1
print("Positive Count:",postive_count,
      "\nNegative Count:",negative_count,
      "\nZero Count:",zero_count)