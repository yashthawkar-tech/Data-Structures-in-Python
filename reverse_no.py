number=12345
reverse_no=0
while number>0:
    remainder=number%10
    reverse_no=reverse_no*10+remainder
    number=number//10
print("Reverse number:",reverse_no)