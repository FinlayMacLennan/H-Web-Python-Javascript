# 805Task3.py
# Standard Algorithms - Linear Search & Counting Occurrences

# Investigate and modify

def getTargetCharacter():
  target = input("Enter the character you are looking for")

  return target

def getCharacters():
  characters = ["Desperate Dan", "Numbskulls", "Dennis the Menace", "Minnie the Minx", "Walter", "Gnasher", "Billy Whizz"]

  return characters

def findCharacterPosition(oneToFind):
  found = False
  foundPosition = -1
  for i in range(len(characters)):
    
    #if.......
    # FINISH OFF THIS CODE
    if characters[i] == target:
      foundPosition = i
      found = True

  return foundPosition

target = getTargetCharacter()
characters = getCharacters()
foundPosition = findCharacterPosition(target)

#. *************MAIN*************
print(target,"was found at", foundPosition)