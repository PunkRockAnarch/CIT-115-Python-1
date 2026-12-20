# Name: Dakota Shepherd
# Assignment: Compound Interest
# Reflection: I loved being able to figure out a formula that I am not used to. I've never truly used compound interest before so this was brand new to me. 
#             My biggest problem was trying to get the compound interest formula formatted correctly into Python. 
#             
#             Three things I learned on this assignment:
#              1. 
#              2.
#              3.



#1. Input
sPrinciple = input("Enter the starting principle: ")
sRate = input("Enter the annual interest rate: ")
sCompound = input("How many times per year is the interest compounded? ")
sYears = input("For how many years will the account earn interest? ")

#2. Convert:
fPrinciple = float(sPrinciple)
fRate = float(sRate)
iCompound = int(sCompound)
iYears = int(sYears)

#3. Compute:
fAmount = fPrinciple * (1 + (fRate / 100) / iCompound) ** (iCompound * iYears)
fInterest = fAmount - fPrinciple

#4. Output:

print(f"At the end of {iYears} years you will have $ {fAmount:,.2f} ")
