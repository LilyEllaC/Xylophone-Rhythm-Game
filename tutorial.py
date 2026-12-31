"""tutorial of how to play the game"""
import pygame
import classes
import utilities as util
import constants as const
import tutorialVariables as tVar
import gameVariables as gVar

# pylint: disable=no-member
# pylint: disable=invalid-name


def playTutorial():
    const.SCREEN.fill(const.LIGHT_BLUE)


    #drawing the keys
    for key in tVar.xyloKeys:
        key.draw()
    #drawing the quit button
    tVar.quitButton.draw()

    #hitting the key
    if tVar.boneHappened and tVar.firstBone:
        key=pygame.key.get_pressed()
        if key[pygame.K_4] or key[pygame.K_f]:
            tVar.popUp=False
            tVar.firstBone=False 
            tVar.timePaused+=pygame.time.get_ticks()-tVar.pauseStarted
        


    #pop up stuff
    checkForPopUp()
    showPopUps()
    if tVar.popUp:
        #having people either click enter to go to the next tutorial step
        key=pygame.key.get_pressed()
        if key[pygame.K_RETURN]:
            tVar.nextButtonPressed=True
            print("next")
        #print("pop-up")
        for bone in tVar.music.bones:
            bone.draw(0)
        
        tVar.nextButton.draw()

        #showing the score and streak manually because of the function its in
        util.toScreen("Score: "+str(round(tVar.music.score, 2)), const.FONT30, const.BLACK, const.WIDTH-100, 40)
        if tVar.music.streak>0:
            tVar.music.maxStreak=len(tVar.music.noteOrder)-1
            util.toScreen("x "+str(round(1+0.05*tVar.music.streak, 2)), const.FONT30, const.STREAK_COLOURS[round((tVar.music.streak/tVar.music.maxStreak)/(tVar.music.maxStreak/tVar.music.maxStreak)*len(const.STREAK_COLOURS))-1], const.WIDTH-50, 50)

        
    else:
        #time counting
        gameState=tVar.music.whenToDrop()
        tVar.music.boneStuff()
        if gameState=="done":
            tVar.nextButtonPressed=False
            #updating the number of perfects on the song
            gVar.totalPerfect+=tVar.music.numPerfect
            return "doneTutorial"
        
    return "tutorial"


def showPopUps():
    if tVar.startHappened and tVar.justStarted:
        startingPopUp()
    if tVar.boneHappened and tVar.firstBone:
        bonePopUp()
    if tVar.successHappened and tVar.firstSuccess:
        successPopUp()
    if tVar.streakHappened and tVar.firstStreak:
        streakPopUp()
    

def checkForPopUp():
    #starting
    if tVar.justStarted and not tVar.startHappened:
        for bone in tVar.music.bones:
            if bone.y>30:
                tVar.popUp=True
                tVar.startHappened=True
                tVar.pauseStarted=pygame.time.get_ticks()
    #first bone
    if tVar.firstBone and not tVar.boneHappened:
        for bone in tVar.music.bones:
            if bone.y>bone.relatedKey.y-bone.height:
                tVar.popUp=True
                tVar.boneHappened=True
                tVar.pauseStarted=pygame.time.get_ticks()
    #success
    if tVar.firstSuccess and not tVar.successHappened:
        for key in tVar.music.xyloKeys:
            if key.scoreWord!="miss :(" and key.scoreWord!="hunh?":
                tVar.popUp=True
                tVar.pauseStarted=pygame.time.get_ticks()
                tVar.successHappened=True
    #streak
    if not tVar.streakHappened and tVar.firstStreak:
        if tVar.music.streak>1.05:
            tVar.popUp=True
            tVar.streakHappened=True
            tVar.pauseStarted=pygame.time.get_ticks()


#the actual pop-up stuff
def startingPopUp():
    tVar.nextButtonPressed=False
    x=100
    y=100
    const.SCREEN.blit(tVar.textBoxStart, (x, y))
    util.toScreen(tVar.startingText[0], const.FONT35, const.BLACK, x+tVar.startWidth//2, y+tVar.startHeight//2)
    tVar.nextButton.x=x+tVar.startWidth-80
    tVar.nextButton.y=y+60

def bonePopUp():
    tVar.nextButtonPressed=False
    x=250
    y=220
    const.SCREEN.blit(tVar.textBoxBone, (x, y))
    util.toScreen(tVar.firstBoneText[0], const.FONT35, const.BLACK, x+tVar.boneWidth//2, y+tVar.boneHeight//2-40)
    util.toScreen(tVar.firstBoneText[1], const.FONT35, const.BLACK, x+tVar.boneWidth//2, y+tVar.boneHeight//2)
    util.toScreen(tVar.firstBoneText[2], const.FONT35, const.BLACK, x+tVar.boneWidth//2, y+tVar.boneHeight//2+40)
    tVar.nextButton.x=x+tVar.boneWidth-80
    tVar.nextButton.y=y+20
    
def successPopUp():
    tVar.nextButtonPressed=False
    x=300
    y=160
    const.SCREEN.blit(tVar.textBoxSuccess, (x, y))
    util.toScreen(tVar.successText[0], const.FONT35, const.BLACK, x+tVar.successWidth//2, y+tVar.successHeight//2-60)
    util.toScreen(tVar.successText[1], const.FONT35, const.BLACK, x+tVar.successWidth//2, y+tVar.successHeight//2-20)
    util.toScreen(tVar.successText[2], const.FONT35, const.BLACK, x+tVar.successWidth//2, y+tVar.successHeight//2+20)
    util.toScreen(tVar.successText[3], const.FONT35, const.BLACK, x+tVar.successWidth//2, y+tVar.successHeight//2+60)
    tVar.nextButton.x=x+tVar.boneWidth-110
    tVar.nextButton.y=y+100

    #stopping the text from going away
    for key in tVar.xyloKeys:
        if key.timer>0:
            key.timer=0.7
      
def streakPopUp():
    tVar.nextButtonPressed=False
    x=180
    y=80
    const.SCREEN.blit(tVar.textBoxStreak, (x, y))
    util.toScreen(tVar.streakText[0], const.FONT35, const.BLACK, x+tVar.streakWidth//2, y+tVar.streakHeight//2-40)
    util.toScreen(tVar.streakText[1], const.FONT35, const.BLACK, x+tVar.streakWidth//2, y+tVar.streakHeight//2)
    util.toScreen(tVar.streakText[2], const.FONT35, const.BLACK, x+tVar.streakWidth//2, y+tVar.streakHeight//2+40)
    tVar.nextButton.x=x+tVar.streakWidth-80
    tVar.nextButton.y=y+60

def checkPresses(event):
    if event.type==pygame.MOUSEBUTTONDOWN:
        if tVar.quitButton.hoveredOver:
            return "intro"
        if tVar.exitButton.hoveredOver:
            tVar.popUp=False
            
        if tVar.nextButton.hoveredOver:
            tVar.nextButtonPressed=True
            print("next, but clicky")

    #doing this here for reasons
    if tVar.nextButtonPressed:
        tVar.popUp=False
        #keeping a counter of how long the game was paused
        tVar.timePaused+=pygame.time.get_ticks()-tVar.pauseStarted
        print("pop up done")
        #stopping actually showing it
        if tVar.startHappened:
            tVar.justStarted=False
        if tVar.boneHappened:
            tVar.firstBone=False
        if tVar.streakHappened:
            tVar.firstStreak=False
        if tVar.successHappened:
            tVar.firstSuccess=False
        tVar.nextButtonPressed=False
    return "tutorial"