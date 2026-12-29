"""Variables that we want to be able to access from another file"""

import classes
import constants as const
# pylint: disable=no-member
# pylint: disable=invalid-name


#getting to the tutorial
tutorialPlayed=False
tutorWidth=500
tutorHeight=400

tutorialRect=(const.WIDTH//2-tutorWidth//2, const.HEIGHT//2-tutorHeight//2, tutorWidth, tutorHeight)
tButtonWidth=150
tButtonHeight=100
tutorialButton=classes.Buttons(const.WIDTH//2-tButtonWidth//2, const.HEIGHT//2+60, tButtonWidth, tButtonHeight, const.RED, const.DARK_RED, "Play", "tutorial_music.txt", "Tutorial")

exitButton=classes.ImagedButtons(const.WIDTH//2+180, const.HEIGHT//2-170, 50, "exitButton.svg", "exitButtonHovered.svg")

music=None
xyloKeys=[]

popUp=False
firstBone=True

#sound effects
currentEffect=0


newHighScore=False
numPerfects=[]


#quit button
quitButton=classes.Buttons(5, 5, 100, 50, const.RED, const.DARK_RED, "BACK", "none")
shopButton=classes.Buttons(const.WIDTH-105, 35, 100, 50, const.BLUE, const.DARK_BLUE, "SHOP", "none")
cheatButton=classes.Buttons(const.WIDTH-5, const.HEIGHT-5, 100, 50, const.LIGHT_MAGENTA, const.MAGENTA, "", "", "", False)


