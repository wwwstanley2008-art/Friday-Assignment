rawLeadBatch = [
    {"json": {"fullName": " amaka okafor ", "emailAddr": " AMAKA.OKAFOR@EXAMPLE.COM ", "spendKobo": 750000, "leadScore": 85}},
    {"json": {"fullName": "tunde bakare", "emailAddr": "tunde@domain.ng", "spendKobo": 120000, "leadScore": 58}},
    {"json": {"fullName": " ", "emailAddr": "invalid@test.com", "spendKobo": 0, "leadScore": 20}}
]

standardizedLeads = []

for record in rawLeadBatch:
    data = record["json"]

    if data["fullName"].strip() == "":
        continue

    fullName = data["fullName"].strip().title()
    email = data["emailAddr"].strip().lower()
    spendNaira = data["spendKobo"] / 100
    score = data["leadScore"]

    if score >= 80:
        priorityTier = "Hot Lead"
    elif score >= 50:
        priorityTier = "Warm Lead"
    else:
        priorityTier = "Cold Lead"

    standardizedLeads.append({
        "json": {
            "fullName": fullName,
            "emailAddr": email,
            "spendNaira": spendNaira,
            "leadScore": score,
            "priorityTier": priorityTier
        }
    })

print(standardizedLeads)