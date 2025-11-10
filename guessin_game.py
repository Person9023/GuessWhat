import time
import random
def p1b1t1(text):
    for c in text:
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(0.1)
def p1b1t2(txt):
    for d in text:
        sys.stdout.write(d)
        sys.stdout.flush()
        time.sleep(1)
word_list = []
p1b1t1("Welcome to the")
p1b1t2("ULTIMATE")
p1b1t1(" guessing game\n")
p1b1t1("I'll go get the word list...\n")
with open("word_list.txt") as f:
  for x in f:
    word_list.append(x)
p1b1t1("Got it!")
length = len(word_list)
num2 = length - 1
num = randint(0,num2)
word = word_list[num]
p1b1t1("Ok, got one\n")
print("_ _ _ _ _ _")
p1b1t1("Guess!\n")
input("Choose a letter:")

