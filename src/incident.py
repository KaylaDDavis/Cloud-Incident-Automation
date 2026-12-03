class Incident:
    def __init__(self,incident_id, description, severity):
        self.incident_id = incident_id
        self.description = description
        self.severity = severity
        self.status = "Open"
        self.assigned_team = "Unassigned"
        
    def display_details(self):
        print(self.incident_id)
        print(self.description)
        print(self.severity)
        print(self.status)
        print(self.assigned_team)
        
    def close_incident(self):
        self.status = "Closed"
        
    def update_status(self, new_status):
        valid_statuses = ["Open", "In Progress", "Resolved", "Closed"]
        
        if new_status in valid_statuses:
            self.status = new_status
        else:
            print("Invalid status")
            
    def update_severity(self, new_severity):
        valid_severities = ["Low", "Medium", "High", "Critical"]
        
        if new_severity in valid_severities:
            self.severity = new_severity
            
        else: 
            print("Invalid severity")
            
    def assign_team(self, new_team):
        valid_teams = ["Network", "Database", "Security", "Application"]
        
        if new_team in valid_teams:
            self.assigned_team = new_team
        
        else:
            print("Invalid team")
            
    def auto_assign_team(self):
        description = self.description.lower()
        
        if "database" in description:
            self.assign_team("Database")
            
        elif "network" in description:
            self.assign_team("Network")
            
        elif "security" in description:
            self.assign_team("Security")
        
        elif "application" in description:
            self.assign_team("Application")
            
        else:
            print("Manual assignment required")
            
    def auto_classify_severity(self):
        description = self.description.lower()
        
        if "outage" in description or "breach" in description:
            self.update_severity("Critical")
            
        elif "failure" in description or "unavailable" in description:
            self.update_severity("High")
            
        elif "slow" in description or "crashing" in description:
            self.update_severity("Medium")
            
        else:
            self.update_severity("Low")
