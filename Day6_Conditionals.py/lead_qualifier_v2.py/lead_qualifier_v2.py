Name = input("Enter Your name: ").title()
Email = input("Enter your email: ").strip().lower()
Role = input("Enter your Role (founder,cto,intern)").strip().lower()
Budget = int(input("Enter Your budget ($): "))
Time_line = int(input("enter timeline in (days): "))
service_needed = input("Enter service you needed (api,agent,chatbot,website)").strip().lower()

lead = {
    "name": Name,
    "email" : Email,
    "role": Role,
    "budget": Budget,
    "time line": Time_line,
    "service needed":service_needed
}
if "@" not in Email or "." not in Email :
    lead["email status"]= "invalid email"

elif "gmail.com" in Email or "yahoo.com" in Email:
   lead["email status"]= "personal email"

else:
    lead["email status"]= "work email"

if Budget >= 1500:
    lead["teir"]= "Enterprise"

elif 500 <= Budget <= 1499:
    lead["teir"]= "Standerd"

elif 0 < Budget <500:
    lead["teir"] = "Nurture"

else:
    (Budget<=0)
    lead["teir"]= "invalid budget"

if(Role ==("founder") or Role=="cto") and Time_line <= 14:
    lead["next_action"]= "Book Call Today"

elif Budget>=500:
    lead["next_action"]= "Send Proposel"

else:
    lead["next_action"]= "Send Drip Emails"

if service_needed == "ai chatbot" and Budget >=1000:
    lead["upsell"]= "Pitch Website + AI Bundle"

else:
    lead["upsell"]= "Single Service only"

print("\n---Lead Qualifeid")
print(lead)



