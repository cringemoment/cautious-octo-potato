words = open("words.txt").read().splitlines()

def findword(targetword, colors):
    for testword in words:
        #grr!!!
        tempword = targetword
        for squareindex, square in enumerate(colors):
            if square == "r" and squareindex == 3:
                break
            if square == 0 and testword[squareindex] in tempword:
                break
            if square == 2:
                if testword[squareindex] != tempword[squareindex]:
                    break
                else:
                    tempword = [char for char in tempword]
                    tempword[squareindex] = "."
                    tempword = ''.join(tempword)
            if square == 1:
                if testword[squareindex] not in tempword or testword[squareindex] == tempword[squareindex]:
                    break
                else:
                    #extra check to avoid some niche edge cases where yellow is processed before green (should be other way around)
                    greencheck = False
                    for v, i in enumerate(testword):
                        if i == testword[squareindex] and i == tempword[v]:
                            greencheck = True

                    if greencheck: break

                    #print(tempword)
                    #print(squareindex)
                    #this is really retarded and unclean but i cant be bothered
                    tempword = [char for char in tempword]
                    tempword[tempword.index(testword[squareindex])] = "."
                    #tempword[squareindex] = "."
                    tempword = ''.join(tempword)
        else:
            return testword

#0 is gray 1 is yellow 2 is green
word = "nomad"
print(findword(word, [1, 0, 0, 0, 1]))
print(findword(word, [0, 0, 2, 2, 2]))
print(findword(word, [0, 0, 0, 0, 1]))
print(findword(word, [1, 0, 0, 0, 1]))
print(findword(word, [1, 0, 1, 0, 1]))
