Rent = int(input("Rent of House: "))
Electricity_unit=int(input("Electricity unit used: "))
Charge_per_unit=int(input("Electricity unit charge: "))
Food_cost=int(input("Food Expenses: "))

Total_bill=Rent+Electricity_unit*Charge_per_unit+Food_cost
print("Total Bill: ",Total_bill)
