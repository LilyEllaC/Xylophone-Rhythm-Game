import constants as const
import utilities as util
import setUp
import gameVariables as g

g.var.music=setUp.makeMusic()
g.var.xyloKeys=g.var.music.xyloKeys


def runGame():
    const.SCREEN.fill(const.LIGHT_BLUE)
    util.toScreen("Yay!", const.FONT40, const.BLACK, const.WIDTH//2, const.HEIGHT//2)


    #drawing the keys
    for key in g.var.xyloKeys:
        key.draw()

    #time counting
    g.var.music.whenToDrop()
    g.var.music.boneStuff()
