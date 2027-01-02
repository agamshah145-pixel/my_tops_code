routes = (
    ("Vande bharat","Ahmedabad","Kashmir","19:00",1500,True),
    ("Sabarmati Express", "Ahmedabad", "Mumbai", "06:10", 492, True),
    ("Pink City Superfast", "Delhi", "Jaipur", "08:30", 280, False),
    ("Deccan Queen", "Mumbai", "Pune", "17:10", 150, True),
    ("Kaveri Mail", "Chennai", "Bengaluru", "22:00", 350, False),
    ("Ganga Express", "Kolkata", "Patna", "19:45", 530, True),
)

for route in routes :
    print("Cities : ", route[1:3], "|", route[-2:])

print("First 3 routes : ", routes[:3])

print("Every second route with a step 2 : ",routes[::2])
