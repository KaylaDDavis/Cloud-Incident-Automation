from incident import Incident

incident10 = Incident("INC-010", "Database outage", "Low")
incident11 = Incident("INC-11", "Password Breach", "High")
incident12 = Incident("INC-12", "Network Failure", "Medium")

incident15 = Incident("INC-015", "Network Outage", "Low")

incidents = [
    incident10,
    incident11,
    incident12,
    incident15
]

for incident in incidents:
    incident.auto_assign_team()
    incident.auto_classify_severity()
    incident.display_details()
    print("-----------------------------")


