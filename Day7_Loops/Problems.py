#  n = int(input("enter a number"))

#  for i in range(1,15):
#      print(f"{n} x {i}, {n * i}")
#   output 140

#  problem 2
#  for days in range(1,6):
#      print(f"Day {days} : Send Cold Email")

# # problem 3 

# emails = ["ali@company.com", "invalid-email", "sara@startup.io", "noatsign.com", "usman@agency.pk"]
# for email in emails:
#     if "@" not in emails:
#         continue
#     print(f"Valid Lead :{emails}")

# # problem 4 
# budgets = [300, 1500, 800, 2500, 450, 1200]
# total_pipeline = 0
# Qaulifeid_count = 0

# for budget in budgets:
#     if budget >= 500:
#         total_pipeline += budget
#         Qaulifeid_count += 1

# print(f"Qaulifeid count : {Qaulifeid_count} | Total pipeline : {total_pipeline}")

        

# budgets = [300, 1500, 800, 2500, 450, 1200]

# for budget in budgets:
#     print(f"Checking budget: $ {budgets}")

#     if budget >= 2000:
#         print(f"VIP Lead found : {budgets} -> Stop")
#         break

monthly_budget = 0

while monthly_budget<=0:
    monthly_budget = int(input("Enter a Valid monthly budget ($) : "))
    print(f"Accepted budget: {monthly_budget}")
    