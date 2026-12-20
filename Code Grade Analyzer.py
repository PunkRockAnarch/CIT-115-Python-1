# Name: Dakota Shepherd
# Assignment: Grade Analyzer
# Reflection: I really enjoyed being able to successfully average out grading and
#             change the final grade from a number grade to a letter grade.
#             I originally struggled with remembering to use else at the end of some
#             if/elise/else computations.
#             I was able to figure out how to drop the lowest grade by using both
#             the "<=" logical operator and the "and" logical operator. It took me
#             one if, 2 elif and 1 else computations to figure the lowest score.
#             3 things I learned on this assignment:
#              1. To get the correct letter grade I needed to use the "and" operator
#                 correctly and calculate it between both ">=" and "<=" operators.
#              2. After having all letter grade calculations done any excess numbers
#                 lower than a 60 needed the else operator to label it an "F" grade.
#              3. Having import sys always at the top of my code allows any sys.exit()
#                 problems to be dismissed easily and stop the program.


import sys

#Named Constants:


#Input:
sNameDWS = input("Name of person that we are calculating the grades for: ")
iTest1DWS = int(input("Test 1: "))
iTest2DWS = int(input("Test 2: "))
iTest3DWS = int(input("Test 3: "))
iTest4DWS = int(input("Test 4: "))
sDropDWS = str( input("Do you wish to drop the lowest grade Y or N?: ").upper())


#Convert:
if iTest1DWS < 0 or iTest2DWS < 0 or iTest3DWS < 0 or iTest4DWS < 0:
    print("Test scores must be greater than 0")
    sys.exit()

if sDropDWS != "Y" and sDropDWS != "N":
    print("Enter Y or N to Drop the Lowest Grade")
    sys.exit()

    
#Compute:
if sDropDWS == "Y":
    if iTest1DWS <= iTest2DWS and iTest1DWS <= iTest3DWS and iTest1DWS <= iTest4DWS:
        fAverageDWS = float((iTest2DWS + iTest3DWS + iTest4DWS) / 3)
    elif iTest2DWS <= iTest1DWS and iTest2DWS <= iTest3DWS and iTest2DWS <= iTest4DWS:
        fAverageDWS = float((iTest1DWS + iTest3DWS + iTest4DWS) / 3)
    elif iTest3DWS <= iTest1DWS and iTest3DWS <= iTest2DWS and iTest3DWS <= iTest4DWS:
        fAverageDWS = float((iTest1DWS + iTest2DWS + iTest4DWS) / 3)
    else: fAverageDWS = float((iTest1DWS + iTest2DWS + iTest3DWS) / 3)
elif sDropDWS == "N":
    fAverageDWS = (iTest1DWS + iTest2DWS + iTest3DWS + iTest4DWS) / 4



if fAverageDWS >= 97.0:
    fGradeDWS = "A+"
elif fAverageDWS >= 94.0 and fAverageDWS <= 96.9:
    fGradeDWS = "A"
elif fAverageDWS >= 90.0 and fAverageDWS <= 93.9:
    fGradeDWS = "A-"
elif fAverageDWS >= 87.0 and fAverageDWS <= 89.9:
    fGradeDWS = "B+"
elif fAverageDWS >= 84.0 and fAverageDWS <= 86.9:
    fGradeDWS = "B"
elif fAverageDWS >= 80.0 and fAverageDWS <= 83.9:
    fGradeDWS = "B-"
elif fAverageDWS >= 77.0 and fAverageDWS <= 79.9:
    fGradeDWS = "C+"
elif fAverageDWS >= 74.0 and fAverageDWS <= 76.9:
    fGradeDWS = "C"
elif fAverageDWS >= 70.0 and fAverageDWS <= 73.9:
    fGradeDWS = "C-"
elif fAverageDWS >= 67.0 and fAverageDWS <= 69.9:
    fGradeDWS = "D+"
elif fAverageDWS >= 64.0 and fAverageDWS <= 66.9:
    fGradeDWS = "D"
elif fAverageDWS >= 60.0 and fAverageDWS <= 63.9:
    fGradeDWS = "D-"
else:
    fGradeDWS = "F"


#Output:
print(f"{sNameDWS} test average is: {fAverageDWS:.1f}")
print("Letter Grade for the test is: ", fGradeDWS)




    

