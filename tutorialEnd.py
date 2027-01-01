"""version of the ending but with tutorial stuff added"""
import pygame
import utilities as util
import constants as const
import classes
import gameVariables as gVar
import tutorialVariables as tVar

# pylint: disable=no-member
# pylint: disable=invalid-name

def showEnd():
    const.SCREEN.fill(const.LIGHT_GREEN)
    util.toScreen("Your Score: "+str(round(tVar.music.score,2)), const.FONT50, const.BLACK, const.WIDTH//2, 100)
    util.toScreen("Number hit: "+str(round(tVar.music.numHit,2))+" / "+str(tVar.music.maxStreak), const.FONT30, const.BLACK, const.WIDTH//2, 150)
    util.toScreen("Number Perfect: "+str(round(tVar.music.numPerfect,2)), const.FONT30, const.BLACK, const.WIDTH//2, 180)
    util.toScreen("Highest Streak: "+str(round(tVar.music.highestStreak,2)), const.FONT30, const.BLACK, const.WIDTH//2, 210)

    #check high score:
    highScore=util.getFromFile(tVar.music.musicFile, len(tVar.music.music)+2)
    if tVar.music.score>float(highScore):
        util.pushToFile(str(round(tVar.music.score,2)), tVar.music.musicFile)
        tVar.newHighScore=True
        print("high SCORE!!!!!!!")
    


    if tVar.newHighScore:
        util.toScreen("New High Score!", const.FONT20, const.PURPLE, const.WIDTH//2, 70)
    
    
    #having a button
    for button in gVar.buttons:
        button.draw()
    gVar.quitButton.draw()
    gVar.shopButton.draw()

    #tutorial stuff
    if not tVar.nextButtonPressed and not tVar.doneHappened:
        popUp1()
    elif not tVar.doneHappened:
        popUp2()
    key=pygame.key.get_pressed()
    if key[pygame.K_RETURN]:
        if tVar.nextButtonPressed:
            tVar.doneHappened=True
        tVar.nextButtonPressed=True



def popUp1():
    tVar.nextButtonPressed=False
    x=200
    y=400
    const.SCREEN.blit(tVar.textBoxDone1, (x, y))
    util.toScreen(tVar.doneText[0], const.FONT35, const.BLACK, x+tVar.doneWidth//2, y+tVar.doneHeight//2-30)
    util.toScreen(tVar.doneText[1], const.FONT35, const.BLACK, x+tVar.doneWidth//2, y+tVar.doneHeight//2)
    util.toScreen(tVar.doneText[2], const.FONT35, const.BLACK, x+tVar.doneWidth//2, y+tVar.doneHeight//2+30)
    tVar.nextButton.x=x+tVar.doneWidth-70
    tVar.nextButton.y=y+80
    tVar.nextButton.draw()

def popUp2():
    x=580
    y=100
    const.SCREEN.blit(tVar.textBoxDone2, (x, y))
    util.toScreen(tVar.doneText[3], const.FONT35, const.BLACK, x+tVar.doneWidth2//2, y+tVar.doneHeight2//2-25)
    util.toScreen(tVar.doneText[4], const.FONT35, const.BLACK, x+tVar.doneWidth2//2, y+tVar.doneHeight2//2+5)
    tVar.nextButton.x=x+tVar.doneWidth2-70
    tVar.nextButton.y=y+70
    tVar.nextButton.draw()

#presses
def checkPresses(event):
    if event.type==pygame.MOUSEBUTTONDOWN:
        print("mouse down")
        for button in gVar.buttons:
            print("checking buttons")
            if button.hoveredOver:
                gVar.music=classes.Music(button.song)
                gVar.xyloKeys=gVar.music.xyloKeys
                #resetting the fact the the most recent play was a new high score
                gVar.newHighScore=False
                print("returning to playing")
                tVar.doneHappened=True
                return "game"
        #having a back button        
        if gVar.quitButton.hoveredOver:
            tVar.doneHappened=True
            return "intro"
        #having a shop button        
        if gVar.shopButton.hoveredOver:
            tVar.doneHappened=True
            print("shop")
            return "shop"
        #next button
        if tVar.nextButton.hoveredOver:
            if tVar.nextButtonPressed:
                tVar.doneHappened=True
            tVar.nextButtonPressed=True

    return "doneTutorial"