#Let's create a function total_calc() that helps us calculate and 
# print out the total amount paid at a restaurant. 
# Given a bill amount and the percentage of the bill amount you decide 
# to pay us a tip (tip_perc ), this function calculates the total amount you should pay.

def total_calc(bill_amount,percentage):
    print(bill_amount+(percentage/100)*bill_amount)
bill=int(input("How much is the bill for you're food?"))
a=int(input("How much money, do you want to tip the waiter?"))
total_calc(bill,a)