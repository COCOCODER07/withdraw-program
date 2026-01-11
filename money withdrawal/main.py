balance = 5000
min_balance = 1000

rules = {"suff_balance", "min_balance_maintain"} # this is the set btw

withdraw_money = int(input("how much money do u want to withdraw?: "))

the_condition = set()

if withdraw_money <= balance:
    the_condition.add("suff_balance")

if (balance - withdraw_money) >= min_balance:
    the_condition.add("min_balance_maintain")

if rules == the_condition:
    balance = balance - withdraw_money
    print("Ur withdraw was succesfull")
    print("The balance remaining is:", balance)
else:
    print("Ur withdraw was not succesfull")
    print("Ur conditions are not correct:", rules - the_condition)