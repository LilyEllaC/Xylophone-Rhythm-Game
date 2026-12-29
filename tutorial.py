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
    x=300
    y=100
    width=200
    height=50
    rect=(x, y, width, height)
    pygame.draw.rect(const.SCREEN, const.WHITE, rect)
    pygame.draw.rect(const.SCREEN, const.BLACK, rect, 15)
    util.toScreen("Keep you eyes on all of the bones as they fall down the page", const.FONT35, const.BLACK, x-width//2, y-height//2)


def bonePopUp():
    print("first bone")
    x=const.WIDTH//2
    y=400
    width=200
    height=150
    rect=(x, y, width, height)
    pygame.draw.rect(const.SCREEN, const.WHITE, rect)
    pygame.draw.rect(const.SCREEN, const.BLACK, rect, 15)
    util.toScreen("Once the bone has starting glowing", const.FONT35, const.BLACK, x-width//2, y-height//2-40)
    util.toScreen("you must press the related key on your keyboard", const.FONT35, const.BLACK, x-width//2, y-height//2)
    util.toScreen("in this case, press either the '4' key or the 'F' key", const.FONT35, const.BLACK, x-width//2, y-height//2+40)
    
def successPopUp():
    print("successful hit")
    x=const.WIDTH//2
    y=400
    width=200
    height=150
    rect=(x, y, width, height)
    pygame.draw.rect(const.SCREEN, const.WHITE, rect)
    pygame.draw.rect(const.SCREEN, const.BLACK, rect, 15)
    util.toScreen("When you succeed in hitting a bone a word will appear.", const.FONT35, const.BLACK, x-width//2, y-height//2-35)
    util.toScreen("It will be either 'perfect!', 'great' or 'ok' depending on how fast you were", const.FONT35, const.BLACK, x-width//2, y-height//2)
    util.toScreen("If you fail to hit it in time it will say 'miss :('", const.FONT35, const.BLACK, x-width//2, y-height//2+35)

    
def streakPopUp():
    print("streak!")
    x=700
    y=100
    width=200
    height=150
    rect=(x, y, width, height)
    pygame.draw.rect(const.SCREEN, const.WHITE, rect)
    pygame.draw.rect(const.SCREEN, const.BLACK, rect, 15)
    util.toScreen("If you succeed in hitting it in time your streak will increase", const.FONT35, const.BLACK, x-width//2, y-height//2)
    util.toScreen("However if you miss one it goes back to 0.", const.FONT35, const.BLACK, x-width//2, y-height//2)
    util.toScreen("A higher streak means more points so try to keep it", const.FONT35, const.BLACK, x-width//2, y-height//2)
    


def checkPresses(event):
    if event.type==pygame.MOUSEBUTTONDOWN:
        
        if tVar.quitButton.hoveredOver:
            return "intro"
        if tVar.exitButton.hoveredOver:
            tVar.popUp=False
            tVar.music.time=pygame.time.get_ticks()
                
    return "tutorial"