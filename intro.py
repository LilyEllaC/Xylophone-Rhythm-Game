"""Code for the intro/title screen"""


import pygame
import utilities as util
import constants as const
import classes
import gameVariables as gVar

# pylint: disable=no-member
# pylint: disable=invalid-name


def showTitleScreen():
    const.SCREEN.blit(const.BACKGROUND, (0,0))
    util.toScreen2("Xylophone",  "Rhythm Game", const.FONT150, const.BLACK, const.WIDTH//2, 130)

    #having a button
    for button in gVar.buttons:
        button.draw()

    #having xylophone keys to play with
    for key in gVar.introKeys:
        key.draw()

def checkPresses(event, gameState):
    if event.type==pygame.MOUSEBUTTONDOWN:
        for button in gVar.buttons:
            if button.hoveredOver:
                gameState="game"
                gVar.music=classes.Music(button.song)
                gVar.xyloKeys=gVar.music.xyloKeys

    return gameState