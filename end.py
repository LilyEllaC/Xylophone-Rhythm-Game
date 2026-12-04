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


    
    #having a button
    for button in gVar.buttons:
        button.draw()


def checkPresses(event):
    if event.type==pygame.MOUSEBUTTONDOWN:
        print("mouse down")
        for button in gVar.buttons:
            print("checking buttons")
            if button.hoveredOver:
                gVar.music=classes.Music(button.song)
                gVar.xyloKeys=gVar.music.xyloKeys
                print("returning to playing")
                return "game"

    return "done"