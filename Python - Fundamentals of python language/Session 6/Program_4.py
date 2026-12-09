num = int(input("Enter the number between 1 to 8 : "))

# Right angle triangle pattern
count = 1
while count <= num :
        print("*" * count)
        count = count + 1

# inverted right angle triangle pattern
while num > 0 :
        print("*" * num)
        num = num - 1


