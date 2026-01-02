import random
accounts = {}
#Add Account 
def add_account(name):
    if name not in accounts:
        acc = random.randint(1000,9999)
        accounts[acc] = {
            "name": name,
            "balance": 0,
            "history" : "Account created"
        }
#deposit money
def deposit_money():
    account_number = int(input("Enter your account number:"))
    if account_number in accounts:
        money = int(input("Enter amount:"))
        accounts[account_number]["balance"] += money
        print("Money Deposited succesfully")
        accounts[account_number["hisory"] ] += money,"Deposit"
    else:
        print("Account not found!!")

#withdraw money
def withdraw_money():
    account_number = int(input("Enter your account number:"))
    if account_number in accounts:
        money = int(input("Enter amount:"))
        accounts[account_number]["balance"] -= money
        print("Money withdrawed succesfully")
        accounts[account_number]["history"] += (money, "withdrawed")
    else:
        print("Account not found!!")

#History
def history():
    account_number = int(input("Enter your account number:"))
    if account_number in accounts:
        print(accounts[account_number["hisory"]])
    else:
        print("NO account found")
    
#menu Setup 
while True:
    print("1.Add Account")
    print("2.Deposit Money")
    print("3.Withdraw Money")
    print("4.Transaction History")
    print("5.Exit")
    
    choice = input("Enter a choice:")
    if choice == "1":
        name = input("Enter a name :")
        add_account(name)
    elif choice == "2":
        deposit_money()
    elif choice == "3":
        withdraw_money()
    elif choice == "4":
        history()
    elif choice == "5":
        print("GOOD BYEEE....")
        break
    else:
        print("Invaild choice ")
        

    