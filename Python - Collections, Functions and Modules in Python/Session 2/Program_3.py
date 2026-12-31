runs = []

for i in range (1, 21) :
    run = int(input(f"Enter the runs over {i}: "))
    runs.append(run)

print(runs)

cumulative = []
for j in range(len(runs)) :
    if j == 0 :
        cumulative.append(runs[0])
    else :
        cumulative.append(cumulative[j-1] + runs[j])

for k in range (len(cumulative)) :
    print(f"Over {k + 1} : {cumulative[k]} runs")

