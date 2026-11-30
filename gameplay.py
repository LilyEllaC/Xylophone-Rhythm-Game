import constants as const
import utilities as util
import setUp
import gameVariables as g


g.var.xyloKeys=setUp.makeXyloKeys(setUp.notes)


def runGame():
    const.SCREEN.fill(const.LIGHT_BLUE)
    util.toScreen("Yay!", const.FONT40, const.BLACK, const.WIDTH//2, const.HEIGHT//2)
    

    #drawing the keys
    for key in g.var.xyloKeys:
        key.draw()
