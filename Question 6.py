morningGateIds = [104, 108, 112, 104, 119, 125]
afternoonGateIds = [112, 125, 130, 142, 130]

morning = set(morningGateIds)
afternoon = set(afternoonGateIds)

bothGates = morning & afternoon
morningOnly = morning - afternoon
allAttendees = morning | afternoon

print("Both Gates:", bothGates)
print("Morning Only:", morningOnly)
print("Total Unique Attendees:", len(allAttendees))