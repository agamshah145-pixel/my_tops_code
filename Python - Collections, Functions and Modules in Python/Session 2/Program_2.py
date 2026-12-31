runs = []

for i in range (1, 21) :
    run = int(input(f"Enter the runs over {i}: "))
    runs.append(run)

highest = runs[0]
lowest = runs[0]

for j in range (len(runs)) :
    print(f"Over {j + 1} : {runs[j]}")
    if runs[j] > highest :
        highest = runs[j]
    elif runs[j] < lowest :
        lowest = runs[j]

print(f"Highest Runs of the over : {runs.index(highest) + 1} ({highest} runs)")
print(f"Lowest Runs of the over : {runs.index(lowest) + 1} ({lowest} runs)")