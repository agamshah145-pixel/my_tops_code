members = [
    ["Agam", 25, "Ahmedabad", 5000, True],
    ["Afzal", 24, "Viramgam", 4000, False],
    ["Hadi", 21, "Bhavnagar", 6000, True],
    ["Mitansh", 22, "Kalol", 3000, False],
    ["Jay", 23, "Mehsana", 3500, True],
    ["Rahul", 27, "Surat", 9000, True],
]

for i in range(len(members)) :
    if members[i][2] == "Ahmedabad" :
        members[i][3] = members[i][3] + 200

members[5][4] = False
members[4][2] = "Rajkot"

for mem in members :
    print("Name : ", mem[0], "| Age : ", mem[1], "| City : ", mem[2], "| Fee : ", mem[3], "| Status : ", mem[4],)