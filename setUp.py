import classes
import constants as const
import utilities as util

notes=["Bb", "C", "D", "Eb", "F", "G", "A", "Bb", "C"]





#creating the xylophone keys
def makeXyloKeys(noteNames):
    numKeys=len(noteNames)
    spacing=(const.WIDTH-const.WIDTH//(2*numKeys))//numKeys
    width=spacing*3//4
    xyloKeys=[]

    for i in range (0,numKeys):
        xyloKeys.append(classes.XyloKeys(notes[i], str(i+1), const.COLOUROPTIONS[i*2], const.COLOUROPTIONS[i*2+1], i*spacing+width//2, width))

    return xyloKeys