badgeName = input("Enter your full name: ")
shiftHours = int(input("Enter your shift hours: "))
zoneCode = input("Enter terminal zone (A, B, or C): ")

totalPayout = shiftHours * 2500

print("\n--- Dispatch Summary ---")
print("Badge Name:", badgeName)
print("Zone Code:", zoneCode[0])
print("Total Payout:", totalPayout)