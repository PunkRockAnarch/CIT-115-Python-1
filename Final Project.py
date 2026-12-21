# Name: Dakota Shepherd
# Assignment: Final Project
# Reflection: What I liked the most about this assignment is the entire concept of it. Being able to
#             create my own little banking system was such a cool idea that I wasn't expecting to do
#             at the end of the semester. It was really enjoyable to calculate everything to a T.
#             I think what I struggled with the most was trying to get my numbers lined up correctly
#             in the created box. Trying to make sure I had enough - and | used and have them lined up
#             was done with a lot of trial and error. Although now I feel happy with my outcome.
#             As I reach the end of my semester in Python Coding I am reminded of everything I was
#             taught and was required to use just about everything to create my final project and design
#             a mini banking system. Making a list correlated to my transaction history was important,
#             passing it into just about 5 other functions. Thanks to the knowledge from my Real Estate
#             analyzer project I was able to make it work correctly. Utilizing my while knowledge from
#             my Compound Interest Loop project I could create viable loops to ask for any calculation
#             prompts. Also, rereading parts of chapter 6 of Python Fourth Edition helped me with
#             creating a stable outFile writing prompt. 

# Input:
def PromptForInput(sPromptDWS):
    fValueDWS = 0.0
    while fValueDWS <= 0:
        try:
            fValueDWS = float(input(sPromptDWS))
            if fValueDWS <= 0:
                print("Enter a number that is > 0")
        except ValueError:
            print("Enter a number that is > 0")
    return fValueDWS

# Deposit:
def Deposit(fBalanceDWS, sTransactionsDWS):
    fDepositAmountDWS = PromptForInput("Enter deposit amount: ")
    fBalanceDWS += fDepositAmountDWS
    sTransactionsDWS.append(f"{'Deposited:':<16}${fDepositAmountDWS:>10,.2f}")
    print(f"Deposit successful! New balance: ${fBalanceDWS:>10,.2f}")
    return fBalanceDWS

# Withdraw:
def Withdraw(fBalanceDWS, sTransactionsDWS):
    fWithdrawAmountDWS = PromptForInput("Enter withdrawal amount: ")
    if fWithdrawAmountDWS > fBalanceDWS:
        print("Insufficient funds.")
    else:
        fBalanceDWS -= fWithdrawAmountDWS
        sTransactionsDWS.append(f"{'Withdrew:':<16}${fWithdrawAmountDWS:>10,.2f}")
        print(f"Withdrawal successful! New balance: ${fBalanceDWS:>10,.2f}")
    return fBalanceDWS

# Balance Check:
def CheckBalance(fBalanceDWS):
    print(f"Your current balance is: ${fBalanceDWS:>10,.2f}")

# Transaction History:
def TransactionHistory(sTransactionsDWS):
    print("Transaction History: ")
    print("+-------------------------------------------+")
    if len(sTransactionsDWS) == 0:
        print(f"| {'No transactions recorded.':<41} |")
    else:
        for sRecordDWS in sTransactionsDWS:
            print(f"| {sRecordDWS:<41} |")
    print("+-------------------------------------------+")

# Interest Application:
def InterestApplication(fBalanceDWS, sTransactionsDWS):
    if fBalanceDWS == 0:
        print("Balance is 0 and no interest will be calculated.")
    else:
        fInterestRateDWS = PromptForInput("Enter interest rate: ")
        fMonthlyRateDWS = (fInterestRateDWS / 100) / 12
        fInterestAmountDWS = fBalanceDWS * fMonthlyRateDWS
        fBalanceDWS += fInterestAmountDWS
        sTransactionsDWS.append(f"{'Interest:':<16}${fInterestAmountDWS:>10,.2f}")
        print(f"Interest applied: {fInterestAmountDWS:>10,.2f}! New balance: ${fBalanceDWS:>10,.2f}")
    return fBalanceDWS

# Produce Statement:
def ProduceStatement(sTransactionsDWS, fBalanceDWS):
    outFileDWS = open("dwsBankStatements.txt", "w")
    outFileDWS.write("Bank Statement\n")
    outFileDWS.write("+-------------------------------------------+\n")
    if len(sTransactionsDWS) == 0:
        outFileDWS.write(f"| {'No transactions recorded.':<41} |\n")
    else:
        for sRecordDWS in sTransactionsDWS:
            outFileDWS.write(f"| {sRecordDWS:<41} |\n")
    outFileDWS.write("+-------------------------------------------+\n")
    outFileDWS.write(f"{'Ending Balance:':<16}${fBalanceDWS:>10,.2f}\n")
    outFileDWS.close()
    print("Thank you for using the banking system and Statement Generated. Goodbye!")

# Calculations:
def main():
    fAccountBalanceDWS = 0.0
    sTransactionHistoryDWS = []
    iChoiceDWS = 0

    while iChoiceDWS != 6:
        print("Welcome to Dakota Shepherd's Python Mini Banking System")
        print("1. Deposit Money")
        print("2. Withdraw Money")
        print("3. Check Balance")
        print("4. View Transaction History")
        print("5. Calculate and Apply Interest")
        print("6. Exit")

        try:
            iChoiceDWS = int(input("Choose an option (1-6): "))
            if iChoiceDWS == 1:
                fAccountBalanceDWS = Deposit(fAccountBalanceDWS, sTransactionHistoryDWS)
            elif iChoiceDWS == 2:
                fAccountBalanceDWS = Withdraw(fAccountBalanceDWS, sTransactionHistoryDWS)
            elif iChoiceDWS == 3:
                CheckBalance(fAccountBalanceDWS)
            elif iChoiceDWS == 4:
                TransactionHistory(sTransactionHistoryDWS)
            elif iChoiceDWS == 5:
                fAccountBalanceDWS = InterestApplication(fAccountBalanceDWS, sTransactionHistoryDWS)
            elif iChoiceDWS == 6:
                ProduceStatement(sTransactionHistoryDWS, fAccountBalanceDWS)
            else:
                print("Choose an option (1-6).")
        except ValueError:
            print("Choose an option (1-6).")

main()
