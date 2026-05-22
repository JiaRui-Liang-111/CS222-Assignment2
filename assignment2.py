# Get user input
people = int(input("Enter the number of people attending the cookout: "))
hotdogs_per_person = int(input("Enter the number of hot dogs per person: "))

# Total hot dogs needed
total_hotdogs = people * hotdogs_per_person

# Fixed package sizes
HOTDOGS_PER_PACKAGE = 10
BUNS_PER_PACKAGE = 8

# Calculate required packages (round up using math.ceil)
import math
hotdog_packages = math.ceil(total_hotdogs / HOTDOGS_PER_PACKAGE)
bun_packages = math.ceil(total_hotdogs / BUNS_PER_PACKAGE)

# Calculate leftovers
leftover_hotdogs = hotdog_packages * HOTDOGS_PER_PACKAGE - total_hotdogs
leftover_buns = bun_packages * BUNS_PER_PACKAGE - total_hotdogs

# Display results
print("Minimum number of hot dog packages required:", hotdog_packages)
print("Minimum number of bun packages required:", bun_packages)
print("Leftover hot dogs:", leftover_hotdogs)
print("Leftover buns:", leftover_buns)