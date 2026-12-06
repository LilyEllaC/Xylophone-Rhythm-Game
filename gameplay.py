"""The code for the actual gameplay"""
import pygame
import constants as const
import utilities as util
import gameVariables as gVar

# pylint: disable=no-member
# pylint: disable=invalid-name

def runGame():
    const.SCREEN.fill(const.LIGHT_BLUE)
    util.toScreen("Yay!", const.FONT40, const.BLACK, const.WIDTH//2, const.HEIGHT//2)


    #drawing the keys
    for key in gVar.xyloKeys:
        key.draw()
    #drawing the quit button
    gVar.quitButton.draw()

    #time counting
    gameState=gVar.music.whenToDrop()
    gVar.music.boneStuff()

    #changing the sound effects
    key=pygame.key.get_pressed()
    if key[pygame.K_SPACE]:
        if not gVar.spaceKeyDown:
            gVar.spaceKeyDown=True
            gVar.currentEffect+=1
            if gVar.currentEffect>len(const.effectOptions)-1:
                gVar.currentEffect=0
            gVar.music.currentFolder=const.effectOptions[gVar.currentEffect]
            for bone in gVar.music.bones:
                bone.folder=const.effectOptions[gVar.currentEffect]
                bone.noise=pygame.mixer.Sound(bone.folder+bone.noiseLabel)
    else:
        gVar.spaceKeyDown=False
    
    #showing what sound effect is happening
    util.toScreen("Mode: "+const.effectOptions[gVar.currentEffect], const.FONT20, const.BLACK, const.WIDTH-100, 20)
    
    return gameState


def checkPresses(event):
    if event.type==pygame.MOUSEBUTTONDOWN:
        
        if gVar.quitButton.hoveredOver:
            return "intro"
                
    return "game"