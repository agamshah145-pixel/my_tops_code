runs = []
cumulative = []

for i in range (1, 21) :
    run = int(input(f"Enter the runs over {i}: "))
    runs.append(run)

for i in range(len(runs)) :
    if i == 0 :
        cumulative.append(runs[0])
    else :
        cumulative.append(cumulative[i-1] + runs[i])

for k in range (len(cumulative)) :
    print(f"Over {k + 1} : {cumulative[k]} runs")

for milestone in [50, 100, 150] :
    reached_over = "not reached"
    for i in range (len(cumulative)) :
        if cumulative[i] >= milestone :
            reached_over = i + 1
            break
    print("Reached", milestone, "in over : ", reached_over)


