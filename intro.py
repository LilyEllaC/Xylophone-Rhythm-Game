"""Code for the intro/title screen"""


import pygame
import utilities as util
import constants as const
import classes
import gameVariables as gVar
import tutorialVariables as tVar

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
            for aKey in gVar.introKeys:
                aKey.folder=gVar.effectsBought[gVar.currentEffect]
    else:
        gVar.spaceKeyDown=False
        
    #showing what sound effect is happening
    util.toScreen("Mode: "+gVar.effectNames[gVar.currentEffect], const.FONT20, const.BLACK, const.WIDTH-100, 20)
        
    #having xylophone keys to play with
    for aKey in gVar.introKeys:
        aKey.draw()
    #shop button
    gVar.shopButton.draw()

    #tutorial Stuff
    if not tVar.tutorialPlayed:
        showTutorialPrompt()
    #pop ups
    if not tVar.soundHappened and len(gVar.effectsBought)>1:
        for i,hasHappened in enumerate(tVar.soundsHappened):
            if not hasHappened:
                popUp(tVar.xs2[i], tVar.ys2[i], tVar.widths2[i], tVar.heights2[i], tVar.textBoxes2[i], tVar.texts2[i], tVar.locations2[i], tVar.buttonXs2[i], tVar.buttonYs2[i])
                break
    #exiting the pop-ups
    key=pygame.key.get_pressed()
    if key[pygame.K_RETURN]:
        for i,hasHappened in enumerate(tVar.shopsHappened):
            if not hasHappened and not tVar.keyDown:
                tVar.keyDown=True
                tVar.shopsHappened[i]=True
                break
    else:
        tVar.keyDown=False
    if key[pygame.K_SPACE] and not tVar.soundsHappened[0] and len(gVar.effectsBought)>1:
        for i,hasHappened in enumerate(tVar.soundsHappened):
            if not hasHappened:
                tVar.soundsHappened[i]=True
                break
        print("next")


def showTutorialPrompt():
    pygame.draw.rect(const.SCREEN, const.WHITE, tVar.tutorialRect)
    pygame.draw.rect(const.SCREEN, const.BLACK, tVar.tutorialRect, 15)
    util.toScreen2("Hi! Before you start playing", "do you want to try the tutorial?", const.FONT40, const.BLACK, const.WIDTH//2, const.HEIGHT//2-60)
    util.toScreen2("You can figure it out without one,", "but I recommend trying.", const.FONT40, const.BLACK, const.WIDTH//2, const.HEIGHT//2)

    tVar.tutorialButton.draw()
    tVar.exitButton.draw()

def checkPresses(event, gameState):
    if event.type==pygame.MOUSEBUTTONDOWN:
        if tVar.tutorialButton.hoveredOver and not tVar.tutorialPlayed:
            gameState="tutorial"
            tVar.music=classes.Music(tVar.tutorialButton.song)
            tVar.music.playPerfect=False
            tVar.xyloKeys=tVar.music.xyloKeys
            tVar.tutorialPlayed=True
            #because the tutorial button is on top, its weird
            print("tutorial")
            
            return gameState
        if tVar.tutorialPlayed:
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
        
        #exiting tutorial
        if tVar.exitButton.hoveredOver:
            tVar.tutorialPlayed=True
        #other tutorial adjacent stuff
        if tVar.nextButton.hoveredOver:
            for i,hasHappened in enumerate(tVar.soundsHappened):
                if not hasHappened:
                    tVar.soundsHappened[i]=True
                    break
        

    
    return gameState

#generic popUp
def popUp(x, y, width, height, textBox, texts, locations, buttonX, buttonY):
    const.SCREEN.blit(textBox, (x, y))
    for i, text in enumerate(texts):
        util.toScreen(text, const.FONT35, const.BLACK, x+width//2, y+height//2+locations[i])

    tVar.nextButton.x=buttonX
    tVar.nextButton.y=buttonY
    tVar.nextButton.draw()