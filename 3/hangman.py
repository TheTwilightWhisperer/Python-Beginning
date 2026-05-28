import random
import string
import os

def getWords(FILEPATH):
  file = open(FILEPATH, "r")
  numLines = file.readline()
  wordList = numLines.split()
  print(len(wordList), " words loaded.\n\n")
  return wordList


def chooseRandomWord(wordList):
  wordChosen = random.choice(wordList)
  return wordChosen

def intro(wordChosen):
  print("Length of the word chosen is: ", len(wordChosen), "\n\n")

def init(FILEPATH):
  wordChosen = chooseRandomWord(getWords(FILEPATH))
  intro(wordChosen)
  return wordChosen


def getInput(lives):
  return input("Enter your guess please: ")

def compareInput(wordChosen, userI):
  if(userI == "exit" or userI == "Exit"):
    os.system('cls' if os.name == 'nt' else 'clear')
    exit("Have a good day!\n\n")

  i = int(0)
  
  while(i < len(wordChosen)):
    if(userI == wordChosen[i]):
      return True
    i = i + 1
  return False

def isCorrect(isTrue, userI, lives):
  if(isTrue == True):
    return lives
  elif(isTrue == False):
    lives = lives - int(1)
    return lives

def initArr(letters_present, wordChosen):
  for j in range(len(wordChosen)):
    letters_present[j] = str("_")


def printLetters(wordChosen, userI, letters_present, k):
  if(k == 0):
    initArr(letters_present, wordChosen)
    k - 1

  i = int (0)
  j = int(0)
  
  while(i < len(wordChosen)):
    if(userI == wordChosen[i]):
      letters_present[i] = userI
    i = i + 1

  guessed_word = ''.join(letters_present.get(i, '_') for i in range (len(wordChosen)))
  print(guessed_word)
  return guessed_word

def tui(lives, wordChosen, userI, letters_present, k):
  print("Lives:", lives)
  guessed_word = printLetters(wordChosen, userI, letters_present, k)
  return guessed_word
  
def victory(wordChosen, guessed_word, lives):
  if(guessed_word == wordChosen):
    print("You have won! Congratulations!\n")
    return 1


def gameover(victoryC):
  if victoryC == 0:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("You lost! Better luck next time!\n")

def loop():
  if(input("Would you like to play again? (Y/n): ").upper() == "Y"):
    os.system('cls' if os.name == 'nt' else 'clear')
    main()
  else:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("\nUnderstandable! Have a good day!\n\n")
    exit

def load(wordChosen, lives, k):
  letters_present = {}
  while(lives >= 1):
    userI = getInput(lives)
    isTrue = compareInput(wordChosen, userI)
    lives = isCorrect(isTrue, userI, lives)
    os.system('cls' if os.name == 'nt' else 'clear')
    guess = tui(lives, wordChosen, userI, letters_present, k)

    victoryC = victory(wordChosen, guess, lives)
    gameover(victoryC)
    if(victoryC == 1):
      break
  loop()


def main():
  k = 1
  lives = int(6)
  FILEPATH = "/home/languages/Python/3/words.txt"
  
  wordChosen = init(FILEPATH)
  load(wordChosen, lives, k)

if __name__ == "__main__":
  main()
