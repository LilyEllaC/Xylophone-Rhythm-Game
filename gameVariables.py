import classes
import constants as const


music=None
xyloKeys=[]

#making buttons for the intro screen
buttons=[]
numButtons=1
songs=["jingle_bells.txt"]
songNames=["Jingle Bells"]
buttonWidth=130
for i in range (0,numButtons):
    buttons.append(classes.Buttons(const.WIDTH//2*numButtons-buttonWidth//2, const.HEIGHT//2, buttonWidth, 100, const.BLUE, const.DARK_BLUE, songNames[i], songs[i]))



