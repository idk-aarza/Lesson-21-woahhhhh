#   Progress to convert roman no.s into integers

def romanToInt(romanInput):
    
    #all roman units with integer equivalent values
    roman= {'M': 1000, 'D': 500, 'C': 100, 'L': 50, 'X': 10, 'V': 5, 'I': 1}
    
    #result
    resultInteger=0
    
    #Go from 0 to len-1 if integer quivalent is greater than next element then add it else subtract it
    
    for i in range(0, len(romanInput)-1):
        if roman[romanInput[i]] < roman[romanInput[i + 1]]:
            resultInteger -= roman[romanInput[i +1]]
        else:
            resultInteger += roman[romanInput[i]]
    return resultInteger + roman[romanInput[-1]]

#Take roman as input from user
roman= input("Input roman numeral:")

#Print the integer
print("Integer equivalent:", romanToInt(roman))