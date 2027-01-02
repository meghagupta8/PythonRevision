drivers = [
    {"name": "Asha", "time": 78.450},
    {"name": "Ben", "time": 79.120},
    {"name": "Chen", "time": 78.210},
    {"name": "Diego", "time": 79.600},
    {"name": "Elif", "time": 78.900},
]
for x in drivers:
    print(x["name"], ":", x["time"])

def fastest_driver(drivers):
    times=[]
    for x in drivers:
     times.append(x["time"])
    for x in drivers:
       if x["time"]==min(times):
              return x["name"]

print("Fastest driver is:",fastest_driver(drivers))

def check_status(time):
    for x in drivers:
        if time<79.0:
            return "Through"
        else:
            return "Out"

for x in drivers:
    print(x["name"], ":", check_status(x["time"]))

t=[]
for x in drivers:
    if check_status(x["time"]) == "Through":
        t.append(x["name"])
print("Drivers who passed:", t)
