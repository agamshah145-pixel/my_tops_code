students = {"Aarav" : (85, 78, 92, 88), "Diya" : (65, 70, 58, 72), "Kabir" : (45, 38, 52, 41), "Meera" : (92, 95, 89, 97), "Rohan" : (30, 35, 48, 28)}

marks = students["Rohan"]
with_grace = list(map(lambda m : min(m + 5, 100), marks))
below_40 = list(filter(lambda m : m < 40, marks))

print("Original marks : ", marks)
print("After 5 grace marks : ", with_grace)
print("Original marks below 40 : ", below_40)

