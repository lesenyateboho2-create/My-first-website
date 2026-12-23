accounts = {}
def create_account(name, password):
    if name in accounts:
        return False
    accounts[name] = {"password": password, "balance": 0, "transactions": []}
    return True 
def deposit(name, amount):
    if name not in accounts:
        return False
    if amount <= 0:
        return False
    accounts[name]["balance"] += amount
    accounts[name]["transactions"].append(f"Deposited: {amount}")
    return True
def withdraw(name, amount):
    if name not in accounts:
        return False
    if amount <= 0:
        return False
    if accounts[name]["balance"] >= amount:
        accounts[name]["balance"] -= amount
        accounts[name]["transactions"].append(f"Withdrawn: {amount}")
        return True
    else:

        return False
def check_balance(name):
    return accounts[name]["balance"]
def transfer(from_name, to_name, amount):
    if from_name not in accounts or to_name not in accounts:
        return False
    if from_name == to_name:
        return False
    if withdraw(from_name, amount):
        deposit(to_name, amount)
        return True
    else:   
        return False
def transaction_history(name):
    if name not in accounts:
        return None
    return accounts[name]["transactions"][-5:]
def login(name, password):
    if name in accounts and accounts[name]["password"] == password:
        return True
    else:
        return False
# TESTING
create_account("Alice", "password123")
create_account("Bob", "securepass")
print(deposit("Alice", 100))  # True
print(deposit("Bob", 50))     # True
print(withdraw("Alice", 30))   # True
print(check_balance("Alice"))  # 70 
print(transfer("Alice", "Bob", 20))  # True
print(check_balance("Alice"))  # 50  
print(transaction_history("Alice"))  # ['Deposited: 100', 'Withdrawn: 30', 'Transferred: 20 to Bob']
print(transaction_history("Bob"))  # ['Deposited: 50', 'Received: 20 from Alice']
print(login("Alice", "password123"))  # True
print(login("Bob", "wrongpass"))  # False
