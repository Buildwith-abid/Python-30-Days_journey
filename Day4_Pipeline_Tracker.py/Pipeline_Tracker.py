STAGES = ("New", "Contacted", "Qualified", "Proposal Sent", "Closed Won")

companies = ["Acme Logistics", "NorthStar Solar", "Apex Freight", "BlueLine Dental"]
deals = [1200, 450, 3000, 850]

# Add new lead and assign stage
new_company = input("Enter company name: ").strip().title()
new_deal = int(input("Enter deal value (USD): "))

companies.append(new_company)
deals.append(new_deal)

print("\nPipeline Stages:")
for index, stage in enumerate(STAGES):
    print(f"{index}: {stage}")

stage_index = int(input("Select stage number: "))
print("Assigned Stage:", STAGES[stage_index])

# Remove a deal by index
remove_index = int(input("\nEnter deal index to remove (e.g. -1 for last): "))
removed_company = companies.pop(remove_index)
removed_deal = deals.pop(remove_index)
print(f"Removed: {removed_company} (${removed_deal})")

# Pipeline summary
print("\n--- Pipeline Summary ---")
print("Active Deals Count:", len(deals))
print("Total Pipeline Value: $", sum(deals))

deals.sort()
print("Sorted Deals:", deals)
print("Lowest Deal: $", deals[0])
print("Highest Deal: $", deals[-1])
print("Top 2 Deals:", deals[-2:]) 
