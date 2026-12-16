students = {"Aarav" : (85, 78, 92, 88), "Diya" : (65, 70, 58, 72), "Kabir" : (45, 38, 52, 41), "Meera" : (92, 95, 89, 97), "Rohan" : (30, 35, 48, 28)}

def get_total(marks) :
    total = 0
    for m in marks :
        total = total + m
    return total

for name in students :
    print(name + ":", get_total(students[name]))

