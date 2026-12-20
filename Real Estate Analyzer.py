# Name: Dakota Shepherd
# Assignment: Real Estate with Lists
# Reflection: I personally liked being able to successfully store all necessary sales values
#             and convert/calculate all of it into a nice readable list when printed out.
#             Even though I liked making the list it was probably what I struggled with the most too.
#             Most specifically getting the list sorted correctly on top of using the len() function.
#             A list is a type of container that holds a chosen set of items put inside square [] brackets.
#             You can also modify the list as you work/run your program. You can use a list by adding items with
#             .append(), removing with .remove(), loop your items and even check the size and total
#             additions to the list.
#             A good example of how I could have used a list in one of my old projects is in the Interplanetary
#             Weight calculator. I could have used a list to store the entire section of repeating gravity
#             factors of every planet and put them into one fleshed out, quick use list. If I ever needed to
#             add a new planet to the setup then all I would need to do is add the string and float to the list
#             instead of typing out its entire calculation again taking up more space in my code.


def getFloatInput(sPromptDWS):
    while True:
        try:
            fValueDWS = float(input(sPromptDWS))
            if fValueDWS <= 0:
                print("Input a number that is greater than 0.")
            else:
                return fValueDWS
        except ValueError:
            print("Input a number that is greater than 0.")

def getMedian(fSalesListDWS):
    iCountDWS = len(fSalesListDWS)
    iMiddleIndexDWS = iCountDWS // 2

    if iCountDWS % 2 == 1:
        fMedianDWS = float(fSalesListDWS[iMiddleIndexDWS])
    else:
        fMedianDWS = (fSalesListDWS[iMiddleIndexDWS - 1] + fSalesListDWS[iMiddleIndexDWS]) / 2

    return fMedianDWS

def main():
    fSalesListDWS = []

    while True:
        fSalesPriceDWS = getFloatInput("Enter property sales value: ")
        fSalesListDWS.append(fSalesPriceDWS)

        while True:
            sRepeatDWS = input("Enter another value Y or N: ")
            if sRepeatDWS == "Y" or sRepeatDWS == "y" or sRepeatDWS == "N" or sRepeatDWS == "n":
                break

        if sRepeatDWS == "N" or sRepeatDWS == "n":
            break

    fSalesListDWS.sort()

    fTotalDWS = 0.0
    for iIndexDWS in range(len(fSalesListDWS)):
        print(f"Property {iIndexDWS + 1} $ {fSalesListDWS[iIndexDWS]:,.2f}")
        fTotalDWS += fSalesListDWS[iIndexDWS]

    fMinDWS = min(fSalesListDWS)
    fMaxDWS = max(fSalesListDWS)
    fAverageDWS = fTotalDWS / len(fSalesListDWS)
    fMedianDWS = getMedian(fSalesListDWS)
    fCommissionDWS = fTotalDWS * 0.03

    print(f"Minimum:    $ {fMinDWS:,.2f}")
    print(f"Maximum:    $ {fMaxDWS:,.2f}")
    print(f"Total:      $ {fTotalDWS:,.2f}")
    print(f"Average:    $ {fAverageDWS:,.2f}")
    print(f"Median:     $ {fMedianDWS:,.2f}")
    print(f"Commission: $ {fCommissionDWS:,.2f}")

main()
