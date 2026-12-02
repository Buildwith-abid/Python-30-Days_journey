n1 = int(input("Enter a number1: "))
n2 = int(input("Enter a number2: "))
n3 = int(input("Enter a number3: "))
n4 = int(input("Enter a number4: "))

if(n1>n2 and n1>n3 and n1>n4):
  print("Greatest number is n1: ",n1)

if(n2>n1 and n2>n3 and n2>n4):
  print("Greatest number is n2:",n2)

elif(n3>n1 and n3>n2 and n3>n4):
  print("Greatest number is n3: ",n3)

elif(n4>n1 and n4>n2 and n4>n3):
  print("Greatest number is n4: ",n4)
