import datetime

# user data
name = "samuel"
goal = "distributed systems architech"
current_date = datetime.datetime.now()

# console output
print(f"--- PROTOCOL INITIATED ---")
print(f"operator: {name}")
print (f"mission: {goal}")
print(f"start date:{current_date.strftime('%d/%m/%Y')}") 
print (f"---------------------------")