# Conditional statements
# 1. Write a function smallest(a,b) to print the smallest of two numbers.

def smallest(a,b):

    if a < b:
        print(a)
    else:
        print(b)

smallest(10,20)

# 2. Write a function largestOfThree(a,b,c) to print the largest of three numbers.

def largestOfThree(a,b,c):

    if a >= b and a >= c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c

print(largestOfThree(10,20,30))

# 3. Write a function checkEvenOdd(num) to check whether a number is even or odd.

def checkEvenOdd(num):

    if num%2 == 0:
        print("Num is Even")
    else:
        print("Num is Odd")

checkEvenOdd(10)

# 4. Write a function checkPositiveNegative(num) to check whether a number is positive, negative or zero.

def checkPositiveNegative(num):

    if num > 0:
        print("Num is positive")
    elif num < 0:
        print("Num is negative")
    else:
        print("Num is zero")

checkPositiveNegative(-3)

# 5. Write a function checkAge(age) to check whether a person is eligible to vote.

def checkAge(age):

    if age>=18:
        print("eligible to vote")
    else:
        print("Not eligible to vote")

checkAge(20)


# 6. Write a function checkDivisible(num) to check whether a number is divisible by both 5 and 10.

def checkDivisible(num):

    if num%5 == 0 and num%10 == 0:
        print("Number is div by both 5 and 10")
    else:
        print("Number is not div by both 5 and 10")

checkDivisible(10)

# 7. Write a function checkVowel(ch) to check whether a given character is a vowel or consonant.

def checkVowel(ch):

    if ch in ['a','e','i','o','u']:
        print(ch," is a vowel")
    else:
        print(ch," is a consonant")

checkVowel('b')

# Single for loop
# 8. Write a function printNumbers(n) to print numbers from 1 to n.

def printNumbers(n):

    for i in range(1,n+1):
        print(i)

printNumbers(10)

# 9. Write a function reverseNumbers(n) to print numbers from n to 1.

def reverseNumbers(n):

    for i in range(n,0,-1):
        print(i)

reverseNumbers(10)


# 10. Write a function printEven(n) to print all even numbers from 1 to n.

def printEven(n):

    for i in range(1,n):
        if i%2 == 0:
            print(i)

printEven(10)

# 11. Write a function printOdd(n) to print all odd numbers from 1 to n.

def printOdd(n):

    for i in range(1,n):
        if i%2 != 0:
            print(i)

printOdd(10)

# 12. Write a function sumNumbers(n) to calculate the sum of numbers from 1 to n.

def sumNumbers(n):
    sum = 0
    for i in range(1,n+1):
        sum += i

    return sum

print("Sum = ",sumNumbers(10))

# 13. Write a function multiplicationTable(n) to print the multiplication table of a given number.

def multiplicationTable(n):

    for i in range(1,11):
        print(n,'*',i,'=',n*i)

multiplicationTable(5)
# 14. Write a function printName(name) to print each character of a name on a separate line.

def printName(name):

    for i in range(len(name)):
        print(name[i])

printName("Ravi")

# 15. Write a function reverseName(name) to print each character of a name in reverse order.

def reverseName(name):

    for i in range(len(name)-1,-1,-1):
        print(name[i])

reverseName("Ravi")

# Functions + Conditional statements + Single for loop
# 16. Write a function countVowels(name) to count the number of vowels in a given name.

def countVowels(name):

    count = 0
    for i in range(len(name)):
        if name[i] in ['a','e','i','o','u']:
            count+=1

    return count

print(countVowels("Ravi"))

# 17. Write a function countEven(nums) to count how many even numbers are present in a list.

def countEven(nums):

    count = 0
    for i in range(len(nums)):
        if nums[i]%2 == 0:
            count+=1 

    return count


print(countEven([1,2,3,4,5,6,7,8]))

# 18. Write a function largestInList(nums) to find the largest number in a list using a single for loop.

def largestInList(nums):

    maxi = nums[0]
    for i in range(1,len(nums)):
        if nums[i]>maxi:
            maxi = nums[i]

    return maxi


print("Largest = ",largestInList([1,2,3,4,5,6,7,8]))

# 19. Write a function countPositive(nums) to count how many positive numbers are present in a list.

def countPositive(nums):
    count = 0
    for i in range(len(nums)):
        if nums[i]>0:
            count+=1

    return count


print(countPositive([1,2,-3,4,-5,6,7,8]))

# 20. Write a function checkPassword(password) to check whether a password contains at least 8 characters using len().

def checkPassword(password):
    if len(password) >= 8:
        print("Yes") 
    else:
        print("No")

checkPassword("password")