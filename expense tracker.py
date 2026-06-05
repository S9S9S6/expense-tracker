# making an updated program in which user tells how much percent he wants to dedicate to each category

total_money = float(input("Type in your total money amount: ").replace(",", ""))

print("You will have different categories such as groceries, rent and petrol along with an emergency sum")

percent_of_groceries = float(input("Type in the percentage you want to dedicate to groceries: "))
percent_of_rent = float(input("Type in the percentage you want to dedicate to rent: "))
percent_of_petrol = float(input("Type in the percentage you want to dedicate to petrol: "))
percent_of_emergency = float(input("Type in the percentage you want to dedicate to emergency: "))

#checking total percentage
total_percent=float(
     percent_of_groceries +
       percent_of_rent +
       percent_of_petrol +
       percent_of_emergency
)
  

#validating the percentage amount
if (
    percent_of_groceries < 0 or
    percent_of_rent < 0 or
    percent_of_petrol < 0 or
    percent_of_emergency < 0
):
    print("Retry, the percentages cannot be negative")
    exit()

elif total_percent > 100:
    print("Error! Total percentage cannot exceed 100.")
    exit()

elif total_percent < 100:
    print(f"You still have unallocated {100 - total_percent}%")
    exit()

else:
    print("Continue")



    groceries = percent_of_groceries / 100 * total_money
    rent = percent_of_rent / 100 * total_money
    petrol = percent_of_petrol / 100 * total_money
    emergency = percent_of_emergency / 100 * total_money

    #showing the user the total amount dedicated to each catogery
    print(f"Here is you groceries amount : {groceries}")
    print(f"Here is you rental amount {rent}")
    print(f"Here is the amount of petrol {petrol}")
    print(f"Here is the amount of emergency {emergency}")


    spending_amount = groceries + rent + petrol + emergency
    present_money = total_money - spending_amount

    print(f"The amount of money you currently have is: {present_money}")
