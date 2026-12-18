transactions = [
    {"category": "food", "amount": -500},
    {"category": "transport", "amount": -150},
    {"category": "food", "amount": -300},
    {"category": "salary", "amount": 50000},
    {"category": "transport", "amount": 150},  # возврат за билет
    {"category": "books", "amount": -1200},
]

def count_post(transactionss):
    data = {}
    for i in transactionss:
        categor = i["category"]
        amount = i["amount"]
        if categor in data:
            summ = data[categor]
            new = summ + amount
            data[categor] = new
        else:
            data[categor] = amount

    data2 = {}
    for i in (data):
        if data[i] < 0:
            data2[i] = data[i] * -1

    return data2

count_post(transactions)




"""
итоговые траты
{
    "food": 800,
    "books": 1200
}
"""
