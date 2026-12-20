# Name: Dakota Shepherd
# Assignment: Compound Loops
# Reflection: I really enjoyed being able to calculate multiple months without having to type in thousands of lines of code.
#             Just one big equation to do it all
#             My biggest struggle was getting the code to recognize when the information entered wasn't a positive numeric value
#             A for loop counts over each item in a sequenze kind of like a list while a while loop continues repeatedly as long as
#             the outcome remains true. For loops are best used when you know how many times you loop while a while loop is used
#             when you don't know how many times the information will repeat.
#             I used while loops for this assignment due to the fact that some equations you won't know the range of months it'd
#             take to calculate the needed amount in terms of money for your goal
#             I believe about 5 or 6 loops are present in my current code
#             Share 3 things you learned on this assignment:
#              1. Try and except functions are really helpful in getting a loop coded properly without crashing
#              2. When using a while loop being able to calculate hundreds of different times in terms of months counted was very
#                 efficient and smooth. Also it helped tremendously so I wouldn't need to type out hundreds of lines for my months.
#              3. Using the except function with ValueError is pivotal in making sure my coding didn't crash when entering in
#                 unnessecary inputs, like entering letters where numbers are required.



fDepositDWS = 0
fInterestPercentageDWS = 0
iMonthsDWS = 0
fGoalsDWS = -1

#Input:
while fDepositDWS <= 0:
    try:
        fDepositDWS = float(input("What is the Original Deposit (positive value): "))
        if fDepositDWS <= 0:
            print("Input must be a positive numeric value")   
    except ValueError:
        print("Input must be a positive numeric value")

while fInterestPercentageDWS <= 0:
    try:
        fInterestPercentageDWS = float(input("What is the Interest Rate (positive value): "))
        if fInterestPercentageDWS <= 0:
            print("Input must be a positive numeric value")
    except ValueError:
        print("Input must be a positive numeric value")

while iMonthsDWS <= 0:
    try:
        iMonthsDWS = int(input("What is the Number of Months (positive value): "))
        if iMonthsDWS <= 0:
            print("Input must be a positive numeric value")
    except ValueError:
        print("Input must be a positive numeric value")

while fGoalsDWS < 0:
    try:
        fGoalsDWS = float(input("What is the Goal Amount (can enter 0 but not negative): "))
        if fGoalsDWS < 0:
            print("Input must be 0 or greater")
    except ValueError:
        print("Input must be 0 or greater")


#Convert:
fInterestRateDWS = (fInterestPercentageDWS / 100) / 12
fAccountBalanceDWS = fDepositDWS
    

#Compute:
for iMonthDWS in range(1, iMonthsDWS + 1):
    fMonthlyInterestDWS = fAccountBalanceDWS * fInterestRateDWS
    fAccountBalanceDWS += fMonthlyInterestDWS
    print(f"Month: {iMonthDWS} Account Balance is: ${fAccountBalanceDWS:,.2f}")

fCompoundDWS = fDepositDWS
iMonthGoalDWS = 0

while fCompoundDWS < fGoalsDWS:
    fMonthlyInterestDWS = fCompoundDWS * fInterestRateDWS
    fCompoundDWS += fMonthlyInterestDWS
    iMonthGoalDWS += 1

if fGoalsDWS > 0:
    print(f"It will take: {iMonthGoalDWS:,} months to reach the goal of ${fGoalsDWS:,.2f}")




    

