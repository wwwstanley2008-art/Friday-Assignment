serverClusterMap = {
    "lagosNode01": "online",
    "abaNode02": "degraded",
    "abujaNode03": "online",
    "kanoNode04": "offline"
}

print("Port Harcourt:", serverClusterMap.get("portHarcourtNode05", "Node Not Provisioned"))

serverClusterMap["abaNode02"] = "online"

lastStatus = serverClusterMap.pop("kanoNode04")

print("Removed Server Status:", lastStatus)
print("Updated Cluster:", serverClusterMap)

activeServers = [name for name, status in serverClusterMap.items() if status == "online"]

print("Active Servers:", activeServers)