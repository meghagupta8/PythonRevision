# You are the race strategist. Simulate a 20-lap race and decide whether your driver should pit.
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

def lap_time(tyre_age):
    return 90+0.2*(tyre_age - 1)

def tyre_status(tyre_age):
    if tyre_age<=3:
        return "Fresh"
    elif tyre_age<=8:
        return "Used"
    else:
        return "Worn"

def run_race(pit_lap, total_laps=20):
    total_time=0
    tyre_age=1
    for lap in range(1, total_laps+1):
        if lap==pit_lap:
            total_time+=22
            tyre_age=1
        lap_time_value=lap_time(tyre_age)
        total_time+=lap_time_value
        print(f"Lap {lap}: Tyre status: {tyre_status(tyre_age)}, Lap time: {lap_time_value:.1f}")
        tyre_age+=1
    return total_time
    
run_race(10)

    