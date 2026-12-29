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
        for bone in tVar.music.bones:
            bone.draw(0)
        
    else:
        #time counting
        gameState=tVar.music.whenToDrop()
        tVar.music.boneStuff()

    checkForPopUp()
    

def checkForPopUp():
    #starting
    if tVar.justStarted:
        for bone in tVar.music.bones:
            if bone.y>30:
                tVar.popUp=True
                startingPopUp()
    #first bone
    if tVar.firstBone:
        for bone in tVar.music.bones:
            if bone.y>bone.relatedKey.y-bone.height:
                tVar.popUp=True
                bonePopUp()

    #success
    if tVar.firstSuccess:
        for key in tVar.music.xyloKeys:
            if key.timer>0:
                tVar.popUp=True
                successPopUp()

    #streak
    if tVar.firstStreak:
        if tVar.music.streak>1.05:
            tVar.popUp=True
            streakPopUp()

def startingPopUp():
    print("starting")
    x=100
    y=100
    const.SCREEN.blit(tVar.textBoxStart, (x, y))
    util.toScreen(tVar.startingText[0], const.FONT35, const.BLACK, x+tVar.startWidth//2, y+tVar.startHeight//2)


def bonePopUp():
    print("first bone")
    x=const.WIDTH//2
    y=400
    const.SCREEN.blit(tVar.textBoxBone, (x, y))
    util.toScreen(tVar.firstBoneText[0], const.FONT35, const.BLACK, x+tVar.boneWidth//2, y+tVar.boneHeight//2-40)
    util.toScreen(tVar.firstBoneText[1], const.FONT35, const.BLACK, x+tVar.boneWidth//2, y+tVar.boneHeight//2)
    util.toScreen(tVar.firstBoneText[2], const.FONT35, const.BLACK, x+tVar.boneWidth//2, y+tVar.boneHeight//2+40)

    
def successPopUp():
    print("successful hit")
    x=const.WIDTH//2
    y=400
    const.SCREEN.blit(tVar.textBoxSuccess, (x, y))
    util.toScreen(tVar.successText[0], const.FONT35, const.BLACK, x+tVar.successWidth//2, y+tVar.successHeight//2-40)
    util.toScreen(tVar.successText[1], const.FONT35, const.BLACK, x+tVar.successWidth//2, y+tVar.successHeight//2)
    util.toScreen(tVar.successText[2], const.FONT35, const.BLACK, x+tVar.successWidth//2, y+tVar.successHeight//2+40)
   
    
def streakPopUp():
    print("streak!")
    x=700
    y=100
    const.SCREEN.blit(tVar.textBoxStreak, (x, y))
    util.toScreen(tVar.streakText[0], const.FONT35, const.BLACK, x+tVar.streakWidth//2, y+tVar.streakHeight//2-40)
    util.toScreen(tVar.streakText[1], const.FONT35, const.BLACK, x+tVar.streakWidth//2, y+tVar.streakHeight//2)
    util.toScreen(tVar.streakText[2], const.FONT35, const.BLACK, x+tVar.streakWidth//2, y+tVar.streakHeight//2+40)


def checkPresses(event):
    if event.type==pygame.MOUSEBUTTONDOWN:
        
        if tVar.quitButton.hoveredOver:
            return "intro"
        if tVar.exitButton.hoveredOver:
            tVar.popUp=False
            tVar.music.time=pygame.time.get_ticks()
                
    return "tutorial"