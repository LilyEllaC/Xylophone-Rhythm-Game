"""showing the final score and ability to reset"""
import pygame
import utilities as util
import constants as const
import classes
import gameVariables as gVar

# pylint: disable=no-member
# pylint: disable=invalid-name


def showEnd():
    const.SCREEN.fill(const.LIGHT_GREEN)
    util.toScreen("Your Score: "+str(round(gVar.music.score,2)), const.FONT50, const.BLACK, const.WIDTH//2, 100)
    util.toScreen("Number hit: "+str(round(gVar.music.numHit,2))+" / "+str(gVar.music.maxStreak), const.FONT30, const.BLACK, const.WIDTH//2, 150)
    util.toScreen("Number Perfect: "+str(round(gVar.music.numPerfect,2)), const.FONT30, const.BLACK, const.WIDTH//2, 180)
    util.toScreen("Highest Streak: "+str(round(gVar.music.highestStreak,2)), const.FONT30, const.BLACK, const.WIDTH//2, 210)

    #check high score:
    highScore=util.getFromFile(gVar.music.musicFile, len(gVar.music.music)+2)
    if gVar.music.score>float(highScore):
        util.pushToFile(str(round(gVar.music.score,2)), gVar.music.musicFile)
        gVar.newHighScore=True
        print("high SCORE!!!!!!!")
        for button in gVar.buttons:
            if button.song==gVar.music.musicFile:
                button.text2="Score: "+str(round(gVar.music.score,2))
                break
    #updating the number of perfects on the song
    #checking which song it is
    songNum=gVar.songs.index(gVar.music.musicFile)
    if gVar.music.numPerfect>gVar.numPerfects[songNum]:
        gVar.numPerfects[songNum]=gVar.music.numPerfect
        for numPerfect in gVar.numPerfects:
            gVar.totalPerfect+=numPerfect
    


    if gVar.newHighScore:
        util.toScreen("New High Score!", const.FONT20, const.PURPLE, const.WIDTH//2, 70)
    
    
    #having a button
    for button in gVar.buttons:
        button.draw()
    gVar.quitButton.draw()
    gVar.shopButton.draw()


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

    return "done"