budget = int(input("Enter a prospect project budget"))

if(budget>1500):
    print("Priority Enterprise Lead")

if 500<= budget <=1500:
    print("Qualified Standard Lead")

if(budget<500):
    print("Low budget")

if(budget==0):
    print("invalid budget entered")

# problem2
Role = input("What is your Role (founder,cto,intern)")
timeline_in_days = int(input("Enter a Timeline in days"))

