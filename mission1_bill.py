demand_charge = 50
Customer_name = input("Please Provide Your Name: ")
E_unit = float(input("Please Provide Electricity Unit: "))

if E_unit < 0:
    print("Wrong Input")
else:
    # Removed lower limits (76, 201) so decimals like 75.5 and 0 work properly
    if E_unit <= 75:
        bill = E_unit * 5
    elif E_unit <= 200:
        bill = (75 * 5) + ((E_unit - 75) * 7)
    elif E_unit <= 300:
        bill = (75 * 5) + (125 * 7) + ((E_unit - 200) * 8)
    else:
        bill = (75 * 5) + (125 * 7) + (100 * 8) + ((E_unit - 300) * 10)

    # Indented inside 'else:' so these don't run on Wrong Input
    subtotal = bill + demand_charge
    vat = subtotal * 0.05
    Total = subtotal + vat

    print(f"Customer: {Customer_name} | Your Bill is {Total:.2f} BDT")
