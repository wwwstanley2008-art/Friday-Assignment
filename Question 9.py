employeeNames = ["Chinedu", "Ngozi", "Emeka", "Zainab"]
extensionNumbers = [401, 402, 403, 494]

employeeDirectory = dict(zip(employeeNames, extensionNumbers))

for name, extension in employeeDirectory.items():
    if extension > 402:
        print("Employee:", name, "| Extension:", extension)