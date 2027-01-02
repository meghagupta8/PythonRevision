#Pit wall simulator
#You are the race strategist. Simulate a 20-lap race and decide whether your driver should pit.
# Use: variables, a for loop, conditions and functions.
# Race rules
# •⁠  ⁠A lap on new tyres takes 90.0 seconds.
# •⁠  ⁠Tyre age is 1 on the first lap with new tyres and rises by 1 each lap.
# •⁠  ⁠Each lap of age after the first adds 0.2 seconds.
# •⁠  ⁠A pit stop adds 22 seconds to that lap, and the next lap starts on new tyres.
# Tasks
# 1.  Write lap_time(tyre_age) that returns the time for one lap.
# 2.  Write tyre_status(tyre_age) that returns Fresh (age 1–3), Used (4–8) or Worn (9 or more).
# 3.  Write run_race(pit_lap) that loops through 20 laps and returns the total time. Use pit_lap = 0 for no stop.
# 4.  Inside the loop, print the lap number, tyre status and lap time to one decimal place.
# 5.  Compare a stop on lap 10 with no stop, and print which is faster and by how much.
# Bonus: make the number of laps a parameter. Try 30 laps and see whether your decision changes.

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
    min_time=min(driver["time"] for driver in drivers)
    return [driver["name"] for driver in drivers if driver["time"] == min_time]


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
