"""The code for the actual gameplay"""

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

    #time counting
    gameState=gVar.music.whenToDrop()
    gVar.music.boneStuff()

    return gameState
