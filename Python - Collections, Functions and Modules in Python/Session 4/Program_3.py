routes = (
    ("Vande bharat","Ahmedabad","Kashmir","19:00",1500,True),
    ("Sabarmati Express", "Ahmedabad", "Mumbai", "06:10", 492, True),
    ("Pink City Superfast", "Delhi", "Jaipur", "08:30", 280, False),
    ("Deccan Queen", "Mumbai", "Pune", "17:10", 150, True),
    ("Kaveri Mail", "Chennai", "Bengaluru", "22:00", 350, False),
    ("Ganga Express", "Kolkata", "Patna", "19:45", 530, True),
)

def reschedule(routes, index, new_time) :
    if index < 0 or index >= len(routes) :
        print("Invalid route number : ")
        return routes

    routes_list = list(routes)
    old_route = routes_list[index]

    route_list = list(old_route)
    route_list[3] = new_time

    new_route = tuple(route_list)

    routes_list[index] = new_route
    print("Old : ", old_route)
    print("New : ", new_route)
    return tuple(routes_list)

routes = reschedule(routes, 2, "08:50")




    
    
            

    