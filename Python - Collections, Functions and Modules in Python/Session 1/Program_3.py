members = [
    ["Agam", 25, "Ahmedabad", 5000, True],
    ["Afzal", 24, "Viramgam", 4000, False],
    ["Hadi", 21, "Bhavnagar", 6000, True],
    ["Mitansh", 22, "Kalol", 3000, False],
    ["Jay", 23, "Mehsana", 3500, True],
    ["Rahul", 27, "Surat", 9000, True],
]

for mem in members :
    if mem[4] == False :
        members.remove(mem)

print("Removed index 0...",members.pop(0))
print("Remaining members : ", members)