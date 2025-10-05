import datetime
# =================================================================
# Task 1: Setup & Introduction 
# =================================================================

print("=" * 50)
print("      DAILY CALORIE TRACKER")
print("=" * 50)
print("Track your daily meals and calories!\n")

# =================================================================
# Task 2: Input & Data Collection 
# =================================================================
while True:
    try:
        calorie_limit = float(input("What's your daily calorie limit? (e.g., 2000): "))
        if calorie_limit > 0:
            break
        print("Please enter a positive number.")
    except ValueError:
        print("Please enter a valid number.")

# Get number of meals
while True:
    try:
        num_meals = int(input("\nHow many meals do you want to enter? "))
        if num_meals > 0:
            break
        print("Please enter at least 1.")
    except ValueError:
        print("Please enter a valid number.")

# Collect meal data
meals = []
for i in range(num_meals):
    print(f"\n--- Meal #{i + 1} ---")
    name = input("Meal name: ")
    
    while True:
        try:
            calories = float(input(f"Calories for {name}: "))
            if calories >= 0:
                break
            print("Calories can't be negative.")
        except ValueError:
            print("Please enter a valid number.")
    
    meals.append({"name": name, "calories": calories})

# Calculate totals
total_calories = sum(meal["calories"] for meal in meals)
average_calories = total_calories / len(meals)

# =================================================================
# Task 3 & 4: Calculations and Warning System
# =================================================================
if total_calories > calorie_limit:
    status = "EXCEEDED LIMIT"
    message = f"🚨 WARNING! You exceeded your limit by {total_calories - calorie_limit:.2f} calories."
else:
    status = "WITHIN LIMIT"
    message = f"✅ Success! You're within your {calorie_limit:.0f} calorie limit."
# =================================================================
# Task 5: Neatly Formatted Output 
# =================================================================

print("\n" + "=" * 50)
print("        DAILY REPORT")
print("=" * 50)
print(f"Daily Limit: {calorie_limit:.0f} calories")
print("-" * 50)
print(f"{'Meal':<20} {'Calories':>10}")
print("-" * 50)

for meal in meals:
    print(f"{meal['name']:<20} {meal['calories']:>10.0f}")

print("-" * 50)
print(f"{'Total:':<20} {total_calories:>10.2f}")
print(f"{'Average/Meal:':<20} {average_calories:>10.2f}")
print("\n" + message)
print("=" * 50 + "\n")

# =================================================================
# Task 6 (Bonus): Save Session Log to File 
# =================================================================

save = input("Save this report to a file? (yes/no): ").lower()

if save == "yes":
    try:
        # Open file for writing
        file = open("calorie_log.txt", "w")
        
        # Write header
        file.write("--- CALORIE TRACKING LOG ---\n")  
        
        # Write date and time
        current_time = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        file.write(f"Date: {current_time}\n")
        
        # Write limit and status
        file.write(f"Daily Limit: {calorie_limit:.0f} calories\n")
        file.write(f"Status: {status}\n\n")
        
        # Write all meals
        file.write("Meals:\n")
        for meal in meals:
            file.write(f"- {meal['name']}: {meal['calories']:.2f} calories\n")
        
        # Write summary
        file.write(f"\nTotal: {total_calories:.2f}\n")
        file.write(f"Average: {average_calories:.2f}\n")
        
        # Close the file
        file.close()
        
        print("✅ Saved to 'calorie_log.txt'!")
        
    except Exception as e:
        print(f"❌ Error saving: {e}")
else:
    print("Not saved. Thanks for using the tracker!")