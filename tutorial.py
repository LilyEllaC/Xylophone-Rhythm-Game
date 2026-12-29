"""tutorial of how to play the game"""
import pygame
import classes
import utilities as util
import constants as const
import tutorialVariables as tVar

# pylint: disable=no-member
# pylint: disable=invalid-name


def playTutorial():
    const.SCREEN.fill(const.LIGHT_BLUE)
    util.toScreen("Tutorial", const.FONT40, const.BLACK, const.WIDTH//2, const.HEIGHT//2)


    #drawing the keys
    for key in tVar.xyloKeys:
        key.draw()
    #drawing the quit button
    tVar.quitButton.draw()

    #time counting
    gameState=tVar.music.whenToDrop()
    tVar.music.boneStuff()
    
    
    return gameState


def checkPresses(event):
    if event.type==pygame.MOUSEBUTTONDOWN:
        
        if tVar.quitButton.hoveredOver:
            return "intro"
                
    return "game"