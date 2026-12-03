fee = 1200
rate = 4.5
name = "Vault"
flag = True
workouts = ["Yoga", "Running", "Cycling"]

traineer = {"name" : "Sandip", "age" : 30}

print("Fee type : ", type(fee))
print("Rate type : ", type(rate))
print("Name type : ", type(name))
print("Flag type : ", type(flag))
print("Workouts type : ", type(workouts))
print("Traineer type : ", type(traineer))

fee_copy = fee
print("ID Fee ", id(fee))
print("ID Fee Copy", id(fee_copy))

fee_copy = 1500
print("ID Fee ", id(fee))
print("ID Fee Copy", id(fee_copy))

