canteen_name = "Navkar School Canteen"
vowel = 0
space = 0

for letter in canteen_name :
    if letter in "aeiouAEIOU" :
        vowel = vowel + 1
    if letter == " " :
        space = space + 1
print("vowel :", vowel)
print("space :", space)