#Take input from the user
num = int(input("Enter a number: "))
rev = 0
#cheking each digit are the same backward and forward
temp = num
while temp>0:
    rem = temp%10
    rev = rem + (rev*10)
    temp = int(temp/10)
#display the result
if rev==num:
    print("\nIt is a Palindrome number")
else:
    print("\nIt is not a Palindrome number")