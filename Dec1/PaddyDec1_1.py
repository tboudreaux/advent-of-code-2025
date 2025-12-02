import numpy as np
import pandas as pd
import re

inputDF = pd.read_csv("inputPaddy.dat", header=None, names = ['Turns'])

startingDial = 50
left = -1 # multiply by left to turn the dial down
right = 1 # multiply by right to turn the dial up (unnessecary but easy to follow)

rePattern = r'^(R|L)(\d{1,3})$'
zeroCounter = 0
newDialPosition = startingDial
print(inputDF.head())
for i, row in inputDF.iterrows():
    matchResult = re.match(rePattern, row['Turns'])
    direction = matchResult.group(1)
    number = int(matchResult.group(2))


    if direction.upper() == "L":
        dialClick = left*number
    elif direction.upper() == "R":
        dialClick =  right*number
    else:
        print("Those naughty elves fucked you")
        break

    newDialPosition += dialClick
    if newDialPosition%100 == 0:
        zeroCounter +=1

print("Whew! My wrist is tired from turning the dial {i} times, but I pointed at ZERO {x} times!".format(i=i, x=zeroCounter))
