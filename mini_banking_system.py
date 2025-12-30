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
    
#menu Setup 
while True:
    print("1.Add Account")
    print("2.Deposit Money")
    print("3.Withdraw Money")
    print("4.Transaction History")
    print("5.Exit")
    break
name = "vikas"
add_account(name)
print(accounts)
    