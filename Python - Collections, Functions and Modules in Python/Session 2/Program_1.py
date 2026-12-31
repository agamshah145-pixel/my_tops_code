runs = []
total = 0
count = 0
for i in range (1, 21) :
    run = int(input(f"Enter the runs over {i}: "))
    runs.append(run)

for j in runs :
    total = total + run
    if j >= 10 :
        count = count + 1
        
print("Total runs in 20 overs : ", total)
print("Total overs to runs 10 or more is : ", count)


