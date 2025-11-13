# Track daily water intake
goal = 6  # cups of water per day
cups = int(input("How many cups of water have you had today? "))

if cups >= goal:
    print("Great job! You've met your water goal!")
elif cups >= 3:
    print("You're halfway there, keep going!")
else:
    print("Try to drink more water today!")
