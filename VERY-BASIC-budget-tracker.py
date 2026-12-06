
##create while loop later so categories aren't finite
##figure out gui
##testing


print("Revised Budget Tracker " \
"Version: 2.0")
print()


income_array = []
i_array = []
expense_array = []
e_array = []



for x in range(5):
    income_type = input("What type(s) of income? (MAX 5): \n")
    i = float(input("How much money?"))
    income_array.append(income_type)
    i_array.append(i)
    print(income_array
         , i_array)

for y in range(5):
    expense_type = input("Type(s) of expenses?: \n")
    e = float(input("How much money?"))
    expense_array.append(expense_type)
    e_array.append(e)
    print(expense_array,
          e_array)

print()

final_amount = sum(i_array)-sum(e_array)

if final_amount < 0:
    
    print("You have 0 dollars left!")
    print("Specifically, you are over budget by",final_amount,"dollars!")
else:
    print("Your remaining budget is",final_amount,"dollars!")


