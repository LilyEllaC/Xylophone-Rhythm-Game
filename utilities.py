"""Commonly used basic functions such a putting to the screen"""

import constants as const
import pygame
import tutorialVariables as tVar

# pylint: disable=invalid-name


#one line of text to screen
def toScreen(words, font, colour, x, y):
    text=font.render(words, True, colour)
    textRect = text.get_rect()
    textRect.center = (x, y)
    const.SCREEN.blit(text, textRect)

#versions for multiple lines
def toScreen2(words1, words2, font, colour, x, y):
    toScreen(words1, font, colour, x, y - font.get_height() // 2)
    toScreen(words2, font, colour, x, y + font.get_height() // 2)



#getting from and pushing to files
def getFromFile(fileName, lineNum):
    with open(fileName, 'r') as file:
        for index, line in enumerate(file):
            if index==lineNum:
                return line.rstrip("\n")
    return "1000"

#push name to file
def pushToFile(score, fileName):
    #opening the file
    with open(fileName, 'r') as file:
        lines=file.readlines()

    
    
    lines[len(lines)-1]=score

    #actually replacing the words
    with open(fileName, 'w') as file:
        file.writelines(lines)


#pausing cause it is so stupid
def getTime():
    if tVar.popUp:
        time=tVar.pauseStarted-tVar.timePaused
    else:
        time=pygame.time.get_ticks()
        time-=tVar.timePaused

    return time