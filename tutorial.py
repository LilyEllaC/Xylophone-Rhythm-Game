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

    if tVar.popUp:
        showPopUp("hello", 100, 500, (100, 500, 100, 100))
        for bone in tVar.music.bones:
            bone.draw(0)
        
    else:
        #time counting
        gameState=tVar.music.whenToDrop()
        tVar.music.boneStuff()

    checkForPopUp()
    

def showPopUp(words, x, y, rect):
    pygame.draw.rect(const.SCREEN, const.WHITE, rect)
    pygame.draw.rect(const.SCREEN, const.BLACK, rect, 5)
    util.toScreen(words, const.FONT30, const.BLACK, x, y)

    tVar.exitButton.draw()

def checkForPopUp():
    if tVar.firstBone:
        for bone in tVar.music.bones:
            if bone.y>bone.relatedKey.y-bone.height:
                tVar.firstBone=False
                tVar.popUp=True


def checkPresses(event):
    if event.type==pygame.MOUSEBUTTONDOWN:
        
        if tVar.quitButton.hoveredOver:
            return "intro"
        if tVar.exitButton.hoveredOver:
            tVar.popUp=False
            tVar.music.time=pygame.time.get_ticks()
                
    return "tutorial"