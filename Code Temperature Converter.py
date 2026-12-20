# Name: Dakota Shepherd
# Assignment: Temp Converter
# Reflection: I really enjoyed being able to code in the "You must enter a F or C"
#             response when inputting the wrong letter/number.
#             I struggled getting the program to correctly compute the second
#             code if the first one didn't work.
#             If/else is used to handle yes or no decisions while if/elif/else checks
#             multiple decisions. Using elif allowed the program to understand that
#             even though an input might not be F for Fahrenheit there's still the other
#             computation it should do, and that is C for Celsius. I used if/elif/else
#             for seamless transitions between F and C computations.
#             3 things I learned on this assignment:
#              1. To use sys.exit() correctly I need to have import sys at the top of
#                 my code.
#              2. Although not entirely new using named constants REALLY goes a long way
#                 and makes coding so much easier with greater fluidity.
#              3. Having .upper() at the end of my input question allowed the program to
#                 understand that the lowercase letter used when typing in for the question
#                 "is the temp F for Fahrenheit or C for Celsius?" will still be
#                 understood as a possible response.



#Named Constants:
fMAX_FAHRENHEIT = 212.0
fMAX_CELSIUS = 100.0

import sys

print("Welcome to Dakota Shepherd's Temp Converter: ")

#Input:
fTempEnteredDWS = float( input("Enter a temperaure: "))
sTempTypeDWS = str( input("Is the temp F for Fahrenheit or C for Celsius?: ").upper())


#Convert:
if sTempTypeDWS != "F" and sTempTypeDWS != "C":
    print("You must enter a F or C")
    sys.exit()

    
#Compute:

if sTempTypeDWS == "F" or sTempTypeDWS == "f":
    if fTempEnteredDWS > fMAX_FAHRENHEIT:
        print("Temp can not be > 212")
    else:
        fCelsiusDWS = ((5.0/9.0) * (fTempEnteredDWS - 32))
        fRoundCelsiusDWS = round(fCelsiusDWS,1)
        print(f"The Celsius equivalent is: {fRoundCelsiusDWS:.1f}")

elif sTempTypeDWS == "C" or sTempTypeDWS == "c":
    if fTempEnteredDWS > fMAX_CELSIUS:
        print("Temp can not be > 100")
    else:
        fFahrenheitDWS = ((9.0/5.0) * (fTempEnteredDWS) + 32)
        fRoundFahrenheitDWS = round(fFahrenheitDWS,1)
        print(f"The Fahrenheit equivalent is: {fRoundFahrenheitDWS:.1f}")







    

