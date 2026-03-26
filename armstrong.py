#Progress to find if a number is an armstrong no

#Take input from the user
number= int(input("Enter your number"))

#Calculate no. of digits
digits= len(str(number))

#Initialize result variable
resultNumber= 0

#Find the sum of the a^digits of each digit
temp=number
while temp> 0:
    digit= temp % 10
    resultNumber += digit**digits
    temp //= 10
    
#display the result
if number== resultNumber:
    print(number,"Isa an armstrong no")
else:
    print(number, "is not an armstrong no")