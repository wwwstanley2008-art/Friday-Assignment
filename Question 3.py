def evaluateStorageSafety(currentTempCelsius):
    print("Above 2:", currentTempCelsius > 2)
    print("Below 8:", currentTempCelsius < 8)
    print("At least 4:", currentTempCelsius >= 4)
    print("At most 6:", currentTempCelsius <= 6)

evaluateStorageSafety(5.4)