
f = open("input.txt")

# Gets list of IDs and their frequency
data = {}
for item in f:
    itemId = int(item)
    if itemId in data:
        data[itemId] += 1
    else:
        data[itemId] = 1

def isGreaterThan(a, b):
    return a > b

def isSmallerThan(a, b):
    return a < b

if len(data) < 3:
    raise ValueError("Expected at least three distinct IDs")

# Ranks the numbers based on their frequency.
# Note: Not using sorted() on purpose to implement my own sorting solution.
def rankThree(rankedList, data, compare):

    for itemId, count in data.items():
        
        (fId, fCount), (sId, sCount), (tId, tCount) = rankedList
        
        if itemId != fId and compare(data[itemId], fCount):
            rankedList.insert(0, (itemId, data[itemId]))
            
        elif itemId != sId and compare(data[itemId], sCount):
            rankedList.insert(1, (itemId, data[itemId]))
            
        elif itemId != tId and compare(data[itemId], tCount):
            rankedList.insert(2, (itemId, data[itemId]))
            
        if len(rankedList) > 3:
            rankedList.pop()
    
    return rankedList
    
    
def printResult(label, rankedList):
    (firstId, _), (secondId, _), (thirdId, _) = rankedList
    product = firstId * secondId * thirdId
    print(f"{label}: {rankedList}")
    print(f"{firstId} * {secondId} * {thirdId} = {product}")


topThree = rankThree([(None, 0)] * 3, data, isGreaterThan)
bottomThree = rankThree([(None, float("inf"))] * 3, data, isSmallerThan)

printResult("Most common", topThree)
printResult("Least common", bottomThree)



