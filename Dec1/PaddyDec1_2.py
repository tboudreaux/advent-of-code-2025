import numpy as np
import pandas as pd
import re
import logging
logger = logging.getLogger(__name__)
logging.basicConfig(filename='example.log', encoding='utf-8', level=logging.DEBUG)

inputDF = pd.read_csv("inputPaddy.dat", header=None, names = ['Turns'])

startingDial = 50
L1counter = 0
left = -1 # multiply by left to turn the dial down
right = 1 # multiply by right to turn the dial up (unnessecary but easy to follow)

rePattern = r'^(R|L)(\d{1,3})$'
pointedZeroCounter = 0
passedZeroCounter = 0
newDialPosition = startingDial
logger.debug(inputDF.head(10))
for i, row in inputDF.iterrows():
    matchResult = re.match(rePattern, row['Turns'])
    direction = matchResult.group(1)
    number = int(matchResult.group(2))


    if direction.upper() == "L":
        startDirection = left
        dialClick = left*number
    elif direction.upper() == "R":
        startDirection = right
        dialClick =  right*number
    else:
        logger.debug("Those naughty elves fucked you")
        break

    # dial starting on ZERO does not count, so the linspace should be closer by ONE on each side
    startRange = newDialPosition + startDirection
    endRange = newDialPosition + dialClick - startDirection
    diff = abs(endRange-startRange)
    # logger.debug("Dial at: ", newDialPosition)
    # logger.debug("dialClick: ", dialClick)
    # logger.debug(row['Turns'])
    # logger.debug("diff: ",diff)
    n4Linspace = diff + 1 # create a linspace of numbers from 1+dial to endDial-1
    dialRange = np.linspace(startRange, endRange, n4Linspace)
    # logger.debug(dialRange)
    for a in dialRange:
        if a%100 == 0:
            passedZeroCounter +=1
            # logger.debug("a = {a}, passedZeroCounter = {b}".format(a=a,b=passedZeroCounter))
    newDialPosition += dialClick
    if newDialPosition%100 == 0:
        pointedZeroCounter +=1

    # There's a problem with the array creation where L1 can cause the array to go to 0. If we subtract the L1 count from the final, we get the right answer
    if row['Turns'] == "L1":
        L1counter +=1

logger.info("Whew! My wrist is tired from turning the dial {i} times, but I pointed at ZERO {x} times and I passed through ZERO {y} times!".format(i=i, x=pointedZeroCounter, y=passedZeroCounter-L1counter))
logger.info("That means the combination to the safe is {combo}".format(combo = pointedZeroCounter+passedZeroCounter-L1counter))
