# Name: Dakota Shepherd
# Assignment: Planetary Weights
# Reflection: My favorite thing I enjoyed about this assignment was utilizing the named constants for quick and easy additions when needing to input the necessary information. It allowed me to not re-input the gravity factor numbers every single time.
#             My biggest problem that still shows during the final output is having the computed weights lined up all in the same location. I really need to understand and figure that problem out.
#             Using the Python formatting option :10,.2f I was able to output my end weight 10 positions to the right of the quote "Weight on (Instert Planet name): ". I was also able to use the .2f to allow the floats to round to the 2nd decimal point.
#             Three things I learned on this assignment:
#              1. Being able to have named constants give a much smoother transition of computations allowing myself to not get overwhelmed.
#              2. To me it seemed best to use double qoutation marks "" when coding just in case I ever need to add more quote marks to my output. Example: "Solar System's planets". Using single quote marks on the outside would mess my entire output up.
#              3. When working inside parenthesis I really enjoyed using the bracket marks {}. This allowed me to read things more clearly, and smoothly type my output translations out.

#Named Constant
nEARTH = 1
nMERCURY = 0.38
nVENUS = 0.91
nMOON = 0.165
nMARS = 0.38
nJUPITER = 2.34
nSATURN = 0.93
nURANUS = 0.92
nNEPTUNE = 1.12
nPLUTO = 0.066

#1. Input
sName = input("What is your name: ")
sEarthWeight = input("What is your weight: ")

#2. Convert:
fWeight = float(sEarthWeight)

#3. Compute:
fMercury = fWeight * nMERCURY
fVenus = fWeight * nVENUS
fMoon = fWeight * nMOON
fMars = fWeight * nMARS
fJupiter = fWeight * nJUPITER
fSaturn = fWeight * nSATURN
fUranus = fWeight * nURANUS
fNeptune = fWeight * nNEPTUNE
fPluto = fWeight * nPLUTO

#4. Output:
print((sName) + " here are your weights on our Solar System's planets: ")


print(f"Weight on Mercury: {fMercury:10,.2f} ")
print(f"Weight on Venus: {fVenus:10,.2f} ")
print(f"Weight on our Moon: {fMoon:10,.2f} ")
print(f"Weight on Mars: {fMars:10,.2f} ")
print(f"Weight on Jupiter: {fJupiter:10,.2f} ")
print(f"Weight on Saturn: {fSaturn:10,.2f} ")
print(f"Weight on Uranus: {fUranus:10,.2f} ")
print(f"Weight on Neptune: {fNeptune:10,.2f} ")
print(f"Weight on Pluto: {fPluto:10,.2f} ")
