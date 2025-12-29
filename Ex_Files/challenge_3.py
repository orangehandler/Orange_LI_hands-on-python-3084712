def encodeString(stringVal):
    # Your code goes here.
    # AAABBCCC
    myList = []
    myCounter = 0
    prevChar = stringVal[0]
  stringVal ="AABBCC"
    for char in stringVal:
        if prevChar != char:
            myList.append((prevChar, myCounter))
            myCounter = 0
        prevChar = char      
        myCounter = myCounter + 1
    
    myList.append((prevChar, myCounter))
    return myList

