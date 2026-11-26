user_input=input("Enter to check pallindrome:\n")
rev=''
for ch in user_input:
    rev =ch + rev
if user_input==rev:
    print("The Number is Pallindrome")
else:
    print("The Number is Not Pallindrome")