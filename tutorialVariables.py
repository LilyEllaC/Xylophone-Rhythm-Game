"""Variables that we want to be able to access from another file"""
import pygame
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
nextButton=classes.ImagedButtons(0, 0, 62, 34, "nextButton.svg", "nextButtonHovered.svg")
exitButton=classes.ImagedButtons(const.WIDTH//2+180, const.HEIGHT//2-170, 50, 50, "exitButton.svg", "exitButtonHovered.svg")
textBox=pygame.image.load("textBox.svg")
nextButtonPressed=False

music=None
xyloKeys=[]


#sound effects
currentEffect=0


#what causes a pause in the tutorial.
popUp=False
#just started
justStarted=True
startingText=["Keep your eyes on the bones as they fall down the page"]
startWidth=700
startHeight=100
textBoxStart=pygame.transform.scale(textBox, (startWidth, startHeight))
startHappened=False

#The first bone
firstBone=True
firstBoneText=["Once the bone has starting glowing", "you must press the related key on your keyboard", "in this case, press either the '4' key or the 'F' key"]
boneWidth=600
boneHeight=150
textBoxBone=pygame.transform.scale(textBox, (boneWidth, boneHeight))
boneHappened=False

#After Success
firstSuccess=True
successText=["When you succeed a word will appear.", "It will be either 'perfect!', 'great' or 'ok'", "depending on how fast you were", "If you fail to hit it in time it will say 'miss :('"]
successWidth=570
successHeight=200
textBoxSuccess=pygame.transform.scale(textBox, (successWidth, successHeight))
successHappened=False

#Streak more than 1.05x
firstStreak=True
streakText=["If you succeed in hitting it in time your streak will increase", "However if you miss one it goes back to 0.", "A higher streak means more points so try to keep it"]
streakWidth=720
streakHeight=150
textBoxStreak=pygame.transform.scale(textBox, (streakWidth, streakHeight))
streakHappened=False

#First Done Screen
firstDoneScreen=True
doneText=["Congratulations on finishing", "the tutorial song! This shows you your", "final score as well as some stats", "Click on the shop button", "to continue the tutorial"]
doneWidth=520
doneHeight=130
textBoxDone1=pygame.transform.scale(textBox, (doneWidth, doneHeight))
doneWidth2=320
doneHeight2=120
textBoxDone2=pygame.transform.scale(textBox, (doneWidth2, doneHeight2))
doneHappened=False

#first time in the shop
firstShopTime=True
shopText=["The xylophone sound effect might get a little boring", "so here's a full shop of new sounds!", "The currency in this shop is the number of perfects you've hit", "See your balance over here!", "Click on the sound effect to hear what they sound like", "When you find one you like, hold shift and click on it again to buy it.", "Return to the intro screen to play with them or buy another"]
shopWidth=300
shopHeight=50
textBoxShop=pygame.transform.scale(textBox, (shopWidth, shopHeight))
shopHappened=False


#first time after having bought something from the shop
firstBoughtSound=True
boughtSoundText=["Now that you've bought some sound effects click space to flip through them", "It'll show up over here which one you are using", "Now you can play this xylophone or start an actual level to hear them"]
soundWidth=300
soundHeight=50
textBoxSound=pygame.transform.scale(textBox, (soundWidth, soundHeight))
soundHappened=False


newHighScore=False
numPerfects=[]


#quit button
quitButton=classes.Buttons(5, 5, 100, 50, const.RED, const.DARK_RED, "BACK", "none")
shopButton=classes.Buttons(const.WIDTH-105, 35, 100, 50, const.BLUE, const.DARK_BLUE, "SHOP", "none")
cheatButton=classes.Buttons(const.WIDTH-5, const.HEIGHT-5, 100, 50, const.LIGHT_MAGENTA, const.MAGENTA, "", "", "", False)

#
timePaused=0
pauseStarted=None
