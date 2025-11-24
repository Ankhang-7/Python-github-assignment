# Welcome message
print("Welcome to my Pyhton program!")

#Ask the user for daily study hours
hours = input("How many hours did you study today?")

# Error handling to make sure the user enters a number
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()

# Calculate weekly study hours
weekly_hours = hours * 7

# Display result
print(f"You are on track to study {weekly_hours} hours this week.")