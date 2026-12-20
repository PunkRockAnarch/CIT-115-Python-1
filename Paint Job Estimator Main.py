# Name: Dakota Shepherd
# Assignment: Paint Job Estimator
# Reflection: I really enjoyed being able to set up the sales tax to calculate based on the state you buy the paint.
#             I mainly struggled with trying to make sure the file name was printed and saved correctly.
#             A function is a set of code that can be reused and called whenever you need it. However it must be
#             defined with a def, parenthesis and name. Don't forget to have the : symbol right after the
#             parenthesis as well. To call it type the chosen name followed by the parenthesis and to return it
#             use the return wording.
#             Share 2 reasons why you should code functions:
#              1. Being able to reuse code will allow less repetition to appear in your program and make it easier
#                 to read. Also it helps with keeping your code more compact instead of having it bloated.
#              2. The code itself will become much easier to locate any errors and see directly where they tie to.
#                 If you find a part of your code that has an error you can inspect that specific function instead
#                 of going through every single piece of code you have typed out. 





import math

def main():
    fWallFeetDWS = getFloatInput("Enter wall space in square feet: ")
    fPaintPriceDWS = getFloatInput("Enter paint price per gallon: ")
    fGallonFeetDWS = getFloatInput("Enter feet per gallon: ")
    fLaborHoursPerGallonDWS = getFloatInput("How many labor hours per gallon: ")
    fLaborChargeDWS = getFloatInput("Labor charge per hour: ")
    sStateDWS = input("State job is in: ")
    sLastNameDWS = input("Customer Last Name: ")

    iGallonsDWS = getGallonsOfPaint(fWallFeetDWS, fGallonFeetDWS)
    fLaborHoursDWS = getLaborHours(fLaborHoursPerGallonDWS, iGallonsDWS)
    fPaintCostDWS = getPaintCost(iGallonsDWS, fPaintPriceDWS)
    fLaborCostDWS = getLaborCost(fLaborHoursDWS, fLaborChargeDWS)
    fTaxRateDWS = getSalesTax(sStateDWS)

    showCostEstimate(iGallonsDWS, fLaborHoursDWS, fPaintCostDWS, fLaborCostDWS, fTaxRateDWS, sLastNameDWS)

def getFloatInput(sPromptDWS):
    while True:
        try:
            fValueDWS = float(input(sPromptDWS))
            if fValueDWS <= 0:
                print("Error: Value must be greater than 0.")
            else:
                return fValueDWS
        except ValueError:
                print("Error: Input must be a numeric value.")

def getGallonsOfPaint(fWallFeetDWS, fGallonFeetDWS):
    return math.ceil(fWallFeetDWS / fGallonFeetDWS)

def getLaborHours(fLaborHoursPerGallonDWS, iGallonsDWS):
    return float(fLaborHoursPerGallonDWS * iGallonsDWS)

def getLaborCost(fLaborHoursDWS, fLaborChargeDWS):
    return float(fLaborHoursDWS * fLaborChargeDWS)

def getPaintCost(iGallonsDWS, fPaintPriceDWS):
    return float(iGallonsDWS * fPaintPriceDWS)

def getSalesTax(sStateDWS):
    sStateUpperDWS = sStateDWS.upper()
    if sStateUpperDWS == "CT":
        return .06
    elif sStateUpperDWS == "MA":
        return .0625
    elif sStateUpperDWS == "ME":
        return .085
    elif sStateUpperDWS == "NH":
        return .0
    elif sStateUpperDWS == "RI":
        return .07
    elif sStateUpperDWS == "VT":
        return .06
    else:
        return 0

def showCostEstimate(iGallonsDWS, fLaborHoursDWS, fPaintCostDWS, fLaborCostDWS, fTaxRateDWS, sLastNameDWS):
    fSubtotalDWS = fPaintCostDWS + fLaborCostDWS
    fTaxAmountDWS = fSubtotalDWS * fTaxRateDWS
    fTotalCostDWS = fSubtotalDWS + fTaxAmountDWS

    
    sOutputDWS = f"Gallons of Paint: {iGallonsDWS}\n"
    sOutputDWS += f"Hours of Labor: {fLaborHoursDWS:,.1f}\n"
    sOutputDWS += f"Paint charges: ${fPaintCostDWS:,.2f}\n"
    sOutputDWS += f"Labor charges: ${fLaborCostDWS:,.2f}\n"
    sOutputDWS += f"Tax: ${fTaxAmountDWS:,.2f}\n"
    sOutputDWS += f"Total cost: ${fTotalCostDWS:,.2f}"

    print(sOutputDWS)

    sFileNameDWS = f"{sLastNameDWS}_PaintJobOutput.txt"
    outFileDWS = open(sFileNameDWS, "w")
    outFileDWS.write(sOutputDWS)
    outFileDWS.close()
    print(f"File: {sFileNameDWS} was created.")

main()
