lead_name = input("Enter lead or Company name : ")
deal_usd = float(input("Enter Estimeted deal in USD : "))
usd_to_pkr_rate = float(input("Enter usd to pkr rate : "))
api_cost_usd = float(input("Enter api cost in usd: "))

deal_to_pkr = deal_usd * usd_to_pkr_rate
net_profit_usd = deal_usd - api_cost_usd
net_profit_pkr = net_profit_usd * usd_to_pkr_rate
is_profitable = net_profit_usd>0
is_high_value = deal_usd>=500 and is_profitable

print("company name",lead_name)
print("deal in usd",deal_usd)
print("Deal to pkr",deal_to_pkr)
print("Net profit in USD",net_profit_usd)
print("Net profit in Pkr",net_profit_pkr)
print("is the Deal is Profitable",is_profitable)
print("is the deal is high value",is_high_value)


