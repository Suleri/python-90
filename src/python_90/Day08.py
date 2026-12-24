options = {"apples":1.99, "bananas":0.99, "carrots":2.5}
weekly_spend = {"groceries":{"apples": 3, "bananas": 5, "carrots": 2}, "staples":{"bread": 2, "milk": 1, "eggs": 12}}
print (weekly_spend)
weekly_spend["groceries"]["milk"] = 1.5
print (weekly_spend)
print(weekly_spend.get("groceries"))
