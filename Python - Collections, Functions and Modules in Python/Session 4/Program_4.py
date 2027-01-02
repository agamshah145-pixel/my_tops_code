routes = (
    ("Vande bharat","Ahmedabad","Kashmir","19:00",1500,True),
    ("Sabarmati Express", "Ahmedabad", "Mumbai", "06:10", 492, True),
    ("Pink City Superfast", "Delhi", "Jaipur", "08:30", 280, False),
    ("Deccan Queen", "Mumbai", "Pune", "17:10", 150, True),
    ("Kaveri Mail", "Chennai", "Bengaluru", "22:00", 350, False),
    ("Ganga Express", "Kolkata", "Patna", "19:45", 530, True),
)

def fare(route) :
    distance = route[4]
    if route[5] :
        amount = distance * 2.10
    else :
        amount = distance * 1.20
    return round(amount, 2) 

for route in routes :
    print(route[0], ":", route[1], "to", route[2], ":", fare(route))
    