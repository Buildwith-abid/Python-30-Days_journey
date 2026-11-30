Stages = ("new", "Contacted", "Qaulifeid")

name = input("Enter Your Name: ").title()
company = input("Enter Company Name: ").strip()
budget = int(input("Enter Budget in (USD)"))
service = input("Enter Services Needed (rag,api,agent)").strip().lower()

lead = {
    "name":name,
    "company" :company,
    "budget" : budget,
    "status" : Stages[0]
   
}

lead.update({"status":Stages[1]})

services = set()
services.add(service)

("\n---Lead Summary---")
print("Name: ",lead.get("name"))
print("Company: ",lead.get("company"))
print("Status: ",lead.get("status"))
print("budget: $",lead.get("budget"))
print("Services: ",services)
