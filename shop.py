"""Showing the screen for the player to buy fun sound effects"""
import random
import pygame
import constants as const
import utilities as util
import gameVariables as gVar
import tutorialVariables as tVar

pygame.mixer.init()
# pylint: disable=no-member
# pylint: disable=invalid-name

def showShop():
    const.SCREEN.fill(const.LIGHT_MAGENTA)
    util.toScreen("Welcome to the shop!", const.FONT50, const.BLACK, const.WIDTH//2, 70)
    util.toScreen2("You can buy sound modifiers here", "The currency is the number of perfects across all of the songs", const.FONT30, const.BLACK, const.WIDTH//2, 120)
    util.toScreen2("Feel free to click on them to hear what they sound like", "To buy them, hold shift and press", const.FONT30, const.BLACK, const.WIDTH//2, 160)
    util.toScreen2("When playing or on the intro screen press space", "to switch between the effects you've bought", const.FONT30, const.BLACK, const.WIDTH//2, 200)
    util.toScreen("Current Balance: "+str(gVar.totalPerfect), const.FONT35, const.BLACK, const.WIDTH-150, 30)

    #going through all of the buttons and drawing them
    for button in gVar.shopButtons:
        button.draw()
    gVar.quitButton.draw()
    gVar.cheatButton.draw()

    #having the pop-ups
    for i,hasHappened in enumerate(tVar.shopsHappened):
        if not hasHappened:
            popUp(tVar.xs[i], tVar.ys[i], tVar.widths[i], tVar.heights[i], tVar.textBoxes[i], tVar.texts[i], tVar.locations[i], tVar.buttonXs[i], tVar.buttonYs[i])
            break
    key=pygame.key.get_pressed()
    if key[pygame.K_RETURN]:
        for i,hasHappened in enumerate(tVar.shopsHappened):
            if not hasHappened and not tVar.keyDown:
                tVar.keyDown=True
                tVar.shopsHappened[i]=True
                break
    else:
        tVar.keyDown=False
    #specific thing to get the outline
    if tVar.shopsHappened[2] and not tVar.shopsHappened[3]:
        const.SCREEN.blit(tVar.glowingShop4, (110, 190))


#generic popUp
def popUp(x, y, width, height, textBox, texts, locations, buttonX, buttonY):
    tVar.nextButtonPressed=False
    const.SCREEN.blit(textBox, (x, y))
    for i, text in enumerate(texts):
        util.toScreen(text, const.FONT35, const.BLACK, x+width//2, y+height//2+locations[i])

    tVar.nextButton.x=buttonX
    tVar.nextButton.y=buttonY
    tVar.nextButton.draw()

def checkPresses(event):
    if event.type==pygame.MOUSEBUTTONDOWN:
        for button in gVar.shopButtons:
            if button.hoveredOver:
                pygame.mixer.Sound(button.song+const.xyloNoisesList[random.randint(0, 19)]).play()
                key=pygame.key.get_pressed()
                #buying it
                
                if (key[pygame.K_LSHIFT] or key[pygame.K_RSHIFT]) and button.text2!="SOLD" and gVar.totalPerfect>=int(button.text2):
                    gVar.effectsBought.append(button.song)
                    gVar.effectNames.append(const.effectNames[const.effectOptions.index(button.song)])
                    gVar.totalPerfect-=int(button.text2)
                    button.text2="SOLD"
        #having a back button        
        if gVar.quitButton.hoveredOver:
            return "intro"
        #cheating
        if gVar.cheatButton.hoveredOver:
            gVar.totalPerfect+=100
        if tVar.nextButton.hoveredOver:
            for i,hasHappened in enumerate(tVar.shopsHappened):
                if not hasHappened:
                    tVar.shopsHappened[i]=True
                    break

    return "shop"
