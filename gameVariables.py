"""Variables that we want to be able to access from another file"""

import classes
import constants as const
# pylint: disable=no-member
# pylint: disable=invalid-name


music=None
xyloKeys=[]



#making buttons for the intro screen
buttons=[]
buttonsPerfect=[]
songs=["jingle_bells.txt", "rudolph_the_rednosed_reindeer.txt", "carol_of_the_bells.txt"]
songNames=["Jingle Bells", "Rudolph", "Carol of /the Bells"]
numButtons=len(songs)
buttonWidth=130
for i in range (0,numButtons):
    if songNames[i].find("/")!=-1:
        text1=songNames[i][:songNames[i].find("/")]
        text2=songNames[i][songNames[i].find("/")+1:]
    else:
        text1=songNames[i]
        text2=""
    buttons.append(classes.Buttons(const.WIDTH*(i+1)//(1+numButtons)-buttonWidth//2, const.HEIGHT//2-60, buttonWidth, 100, const.BLUE, const.DARK_BLUE, text1, songs[i], text2))
    buttonsPerfect.append(classes.Buttons(const.WIDTH*(i+1)//(1+numButtons)-buttonWidth//2, const.HEIGHT//2+45, buttonWidth, 50, const.BLUE, const.DARK_BLUE, "Perfect", songs[i], "Example"))


#sound effects
currentEffect=0


newHighScore=False
numPerfects=[]
for i in range(0, len(songs)):
    numPerfects.append(0)
totalPerfect=0

#quit button
quitButton=classes.Buttons(5, 5, 100, 50, const.RED, const.DARK_RED, "BACK", "none")
shopButton=classes.Buttons(const.WIDTH-105, 35, 100, 50, const.BLUE, const.DARK_BLUE, "SHOP", "none")
cheatButton=classes.Buttons(const.WIDTH-5, const.HEIGHT-5, 100, 50, const.LIGHT_MAGENTA, const.MAGENTA, "", "", "", False)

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

#creating the keys for the intro screen
for i in range (0,numKeys):
    introKeys.append(classes.XyloKeys(noteNames[i], str(i+1), const.keys[i], const.otherKeys[i], const.COLOUROPTIONS[i*2], const.COLOUROPTIONS[i*2+1], i*spacing+width//2, width, noteNoises[i], "sounds", True))
    
#shop buttons
numButtons=len(const.effectOptions)
buttonsSize=const.WIDTH//6
buttonsXs=[const.WIDTH//5-(buttonsSize//2), const.WIDTH*2//5-(buttonsSize//2), const.WIDTH*3//5-(buttonsSize//2), const.WIDTH*4//5-(buttonsSize//2)]
buttonsXs=[const.WIDTH//4-(buttonsSize//2), const.WIDTH*2//4-(buttonsSize//2), const.WIDTH*3//4-(buttonsSize//2)]
buttonsYs=[const.HEIGHT//3+30, const.HEIGHT*2//3]
soundCosts=[0, 10, 20, 30, 40, 50, 60, 70]
shopButtons=[]
yValue=0

for i in range(1, numButtons):
    if i==4:
        yValue=1
    shopButtons.append(classes.Buttons(buttonsXs[i%3], buttonsYs[yValue], buttonsSize, buttonsSize, const.COLOUROPTIONS[i*2], const.COLOUROPTIONS[2*i+1], const.effectNames[i], const.effectOptions[i], str(soundCosts[i])))

effectsBought=["sounds"]
effectNames=["Normal"]