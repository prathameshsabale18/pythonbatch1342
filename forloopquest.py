# Print numbers from 1 to 100

for i in range(1, 101):
    print(i)

#. Print numbers from 100 to 1

for i in range(100, 0, -1):
    print(i)

# 3. Print numbers from -20 to 20

for i in range(-20, 21):
    print(i)

# 4. Print numbers from 10 to -10

for i in range(10, -11, -1):
    print(i)

# 5. Print even numbers from 1 to 100

for i in range(2, 101, 2):
    print(i)

# 6. Print odd numbers from 1 to 100

for i in range(1, 101, 2):
    print(i)

# 7. Print multiples of 7 from 7 to 140

for i in range(7, 141, 7):
    print(i)

# 8. Print numbers from 50 to 150, increasing by 5

for i in range(50, 151, 5):
    print(i)

# 9. Print numbers from -50 to 50, increasing by 10

for i in range(-50, 51, 10):
    print(i)

# 10. Print Python 20 times with the iteration number

for i in range(1, 21):
    print("Python", i)

# 11. Numbers from 1 to 100 divisible by both 3 and 5

for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print(i)

# 12. Numbers divisible by 4 but not by 8

for i in range(1, 101):
    if i % 4 == 0 and i % 8 != 0:
        print(i)

# 13. Numbers from 1 to 100 that end in 7

for i in range(1, 101):
    if i % 10 == 7:
        print(i)

# 14. Numbers from 1 to 100 whose last digit is even

for i in range(1, 101):
    if (i % 10) % 2 == 0:
        print(i)

# 15. Numbers from 100 to 1 divisible by 9

for i in range(100, 0, -1):
    if i % 9 == 0:
        print(i)

# 16. Square of each number from 1 to 20

for i in range(1, 21):
    print(i, "squared =", i ** 2)

# 17. Cube of each number from 1 to 10

for i in range(1, 11):
    print(i, "cubed =", i ** 3)

# 18. Multiplication table of 8

for i in range(1, 11):
    print("8 x", i, "=", 8 * i)

# 19. Multiplication table of num

num = 6

for i in range(1, 11):
    print(num, "x", i, "=", num * i)

# 20. Count numbers from 1 to 100 divisible by 6

count = 0

for i in range(1, 101):
    if i % 6 == 0:
        count += 1

print(count)


# 21. Sum numbers from 1 to 100

total = 0

for i in range(1, 101):
    total += i

print(total)

# 22. Sum even numbers from 1 to 100

total = 0

for i in range(2, 101, 2):
    total += i

print(total)

# 23. Sum odd numbers from 1 to 100

total = 0

for i in range(1, 101, 2):
    total += i

print(total)

# 24. Sum multiples of 5 from 1 to 100

total = 0

for i in range(5, 101, 5):
    total += i

print(total)

# 25. Factorial of 5

fact = 1

for i in range(1, 6):
    fact *= i

print(fact)

# 26. Factorial of num

num = 5
fact = 1

for i in range(1, num + 1):
    fact *= i

print(fact)

# 27. First 10 multiples of 12

for i in range(1, 11):
    print(12 * i)

# 28. Sum of squares from 1 to 10

total = 0

for i in range(1, 11):
    total += i ** 2

print(total)

# 29. Count numbers from 1 to 200 divisible by 7

count = 0

for i in range(1, 201):
    if i % 7 == 0:
        count += 1

print(count)

# 30. Product of numbers from 1 to 10

product = 1

for i in range(1, 11):
    product *= i

print(product)

#31 .Print uppercase letters A to Z using chr()

for i in range(65, 91):
    print(chr(i))

# 32. Print lowercase letters a to z using chr()

for i in range(97, 123):
    print(chr(i))

# 33. Print ASCII value of each uppercase letter

for i in range(65, 91):
    print(chr(i), ord(chr(i)))

# 34. Print each character in ramesh@123

text = "ramesh@123"

for ch in text:
    print(ch)

# 35. Count characters in a string without len()

text = "Python"
count = 0

for ch in text:
    count += 1

print(count)

# 36. Count digits in 123456789

num = 123456789
count = 0

for digit in str(num):
    count += 1

print(count)