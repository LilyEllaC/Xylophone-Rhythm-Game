"""Variables that we want to be able to access from another file"""

import classes
import constants as const
# pylint: disable=no-member
# pylint: disable=invalid-name


music=None
xyloKeys=[]

#making buttons for the intro screen
buttons=[]
numButtons=3
songs=["jingle_bells.txt", "carol_of_the_bells.txt", "sleigh_ride.txt"]
songNames=["Jingle Bells", "Carol of the Bells", "Sleigh Ride"]
buttonWidth=130
for i in range (0,numButtons):
    buttons.append(classes.Buttons(const.WIDTH*(i+1)//(1+numButtons)-buttonWidth//2, const.HEIGHT//2, buttonWidth, 100, const.BLUE, const.DARK_BLUE, songNames[i], songs[i]))




#|              |    |             |    |                  |
newHighScore=False

#intro keys
introKeys=[]
noteNames=["C4", "D4", "E4", "F4", "G4", "A5", "B5", "C5"]
noteNoises=[]
#getting all of the sound effects
for note in noteNames:
    noteNoises.append(const.xyloNoisesList[const.soundEffectOrder.index(note)])


numKeys=len(noteNames)
spacing=(const.WIDTH-const.WIDTH//(2*numKeys))//numKeys
width=spacing*3//4

#quit button
quitButton=classes.Buttons(5, 5, 100, 50, const.RED, const.DARK_RED, "BACK", "none")


#creating the keys for the intro screen
for i in range (0,numKeys):
    introKeys.append(classes.XyloKeys(noteNames[i], str(i+1), const.keys[i], const.COLOUROPTIONS[i*2], const.COLOUROPTIONS[i*2+1], i*spacing+width//2, width, noteNoises[i], True))
    
