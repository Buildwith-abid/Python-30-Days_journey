lead = [
       {"Company": "Arif Logistices", "budget": 800 ,"Active": False},
       {"Company" : "khan technology", "budget" : 200, "Active": True},
       {"Company" : "Hamza Traders", "budget" : 1400, "Active": True},
       {"Company" : "Farhan Transport", "budget" : 500, "Active": True},
       {"Company" : "Flow Dentel", "budget" : 3000, "Active": False},
       {"Company" : "Shah agency", "budget" : 1000, "Active": False},
 
]

qualifeid_count = 0
total_pipeline = 0

for iteam in lead:
    if not iteam["Active"]:
        print(f"skiping inactive : {iteam['Company']}")

    elif iteam["budget"] <500:
        print(f"skiping low budget : {iteam['Company']} : {iteam['budget']}")
    
    else:
        qualifeid_count += 1
        total_pipeline += iteam["budget"]

    if iteam["budget"] >= 2500:
            print(f"[VIP] : {iteam['Company']} : {iteam['budget']}")
       
    else:
        print(f"[Qualifeid] : {iteam['Company']} : {iteam['budget']}")

print("-" * 40)
print(f"Qualified leads: {qualifeid_count} | Total pipeline: ${total_pipeline}")
