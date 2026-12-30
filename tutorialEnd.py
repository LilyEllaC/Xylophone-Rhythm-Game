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
    #updating the number of perfects on the song
    gVar.totalPerfect+=tVar.music.numPerfect


    if tVar.newHighScore:
        util.toScreen("New High Score!", const.FONT20, const.PURPLE, const.WIDTH//2, 70)
    
    
    #having a button
    for button in gVar.buttons:
        button.draw()
    tVar.quitButton.draw()
    tVar.shopButton.draw()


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
                return "game"
        #having a back button        
        if gVar.quitButton.hoveredOver:
            return "intro"
        #having a shop button        
        if gVar.shopButton.hoveredOver:
            return "shop"

    return "doneTutorial"