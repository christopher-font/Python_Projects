def question(question, key):
    answer = input(question)
    if answer.lower() == key:
        print("Correct!")
        return 1
    else:
        print("Incorrect!")
    return 0

print("Hello, welcome to the quiz game!")
score = 0
playing = input("Would you like to play? ")

if playing.lower() != "yes":
    quit()

score += question("What does CPU stand for? ", "central processing unit")
score += question("Do cats like to be petted? ", "yes")
score += question("2 + 2 = ? ", "4")
score += question("Is privacy a human right? ", "no")
score += question("What does RAM stand for? ", "random access memory")
score += question("Is gender a construct? ", "yes")
score += question("2 * 6 = ? ", "12")
score += question("What is an albatross? ", "bird")
score += question("Do cats need fur? ", "no")
score += question("Is this a good quiz? ", "yes")

print("Finished!")
print("Total Score %d/10" % score)
