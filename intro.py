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
    util.toScreen2("Xylobone",  "Rhythm Game", const.FONT150, const.BLACK, const.WIDTH//2, 130)

    #having a button
    for button in gVar.buttons:
        button.draw()
    for button in gVar.buttonsPerfect:
        button.draw()
    #adjusting the sound for intro
    key=pygame.key.get_pressed()
    if key[pygame.K_SPACE]:
        if not gVar.spaceKeyDown:
            gVar.spaceKeyDown=True
            gVar.currentEffect+=1
            if gVar.currentEffect>len(gVar.effectsBought)-1:
                gVar.currentEffect=0
            for key in gVar.introKeys:
                key.folder=gVar.effectsBought[gVar.currentEffect]
    else:
        gVar.spaceKeyDown=False
        
    #showing what sound effect is happening
    util.toScreen("Mode: "+gVar.effectNames[gVar.currentEffect], const.FONT20, const.BLACK, const.WIDTH-100, 20)
        
    #having xylophone keys to play with
    for key in gVar.introKeys:
        key.draw()
    #shop button
    gVar.shopButton.draw()

def checkPresses(event, gameState):
    if event.type==pygame.MOUSEBUTTONDOWN:
        for button in gVar.buttons:
            if button.hoveredOver:
                gameState="game"
                gVar.music=classes.Music(button.song)
                gVar.xyloKeys=gVar.music.xyloKeys
        for button in gVar.buttonsPerfect:
            if button.hoveredOver:  
                gameState="game"
                gVar.music=classes.Music(button.song)
                gVar.music.playPerfect=True
                gVar.xyloKeys=gVar.music.xyloKeys
        #having a shop button        
        if gVar.shopButton.hoveredOver:
            return "shop"
        
    return gameState