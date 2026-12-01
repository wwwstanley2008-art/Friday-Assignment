legacyProductCode = "NG-ABA-2024"
approvedYears = [2023, 2024, 2025]

try:
    legacyProductCode[7] = "6"
except TypeError:
    print("Error: Strings cannot be changed directly.")

approvedYears.append(2026)

newProductCode = "NG-ABA-" + str(approvedYears[-1])

print("Approved Years:", approvedYears)
print("New Product Code:", newProductCode)