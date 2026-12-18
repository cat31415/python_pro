

data = {}

def banck():
    while True:
        num = input(">>")
        if num == 1:
            def add_balnce(name : str, balane : int):
                data[name] = balane 
        elif num == 2:
            def withdraw_balance(name : str, balane : int):
                bal = data[name]
                new_bal = bal - balane
                data[name] = new_bal
        elif num == 3:
            def transfer(name : str, name2 : str, bal : int):
                user1 = data[name] 
                user2 = data[name2]
                transfer_user = user1 - bal




