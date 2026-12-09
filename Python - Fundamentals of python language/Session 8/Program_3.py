password = input("Enter the password : ")

digit_count = 0
upper_count = 0
lower_count = 0 
special_count = 0

for i in password :
    if i.isdigit() :
        digit_count = digit_count + 1
    elif i.isupper() :
        upper_count = upper_count + 1
    elif i.islower() :
        lower_count = lower_count + 1
    else : 
        special_count = special_count + 1

print("Digiit Count : ", digit_count)
print("Upper Count : ", upper_count)
print("Lower Count : ", lower_count)
print("Special Count : ", special_count)

     

if len(password) >= 8 and digit_count >= 1 and upper_count >= 1 and lower_count >= 1 and special_count >= 1:
    print("Your Password is Strong.")
elif len(password) >= 6 and digit_count >= 1 and (upper_count + lower_count) >= 1:
    print("Your password is Medium.")
else :
    print("Your Password is Week.")
