"""Variables that we want to be able to access from another file"""
import pygame
import classes
import constants as const
# pylint: disable=no-member
# pylint: disable=invalid-name

key=pygame.key.get_pressed()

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
glowingArea=pygame.image.load("glowing.svg")
nextButtonPressed=False

music=None
xyloKeys=[]

keyDown=False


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
glowingStart=pygame.transform.scale(glowingArea, (600, 150))
startHappened=False

#The first bone
firstBone=True
firstBoneText=["Once the bone has starting glowing", "you must press the related key on your keyboard", "in this case, press either the '4' key or the 'F' key"]
boneWidth=600
boneHeight=150
textBoxBone=pygame.transform.scale(textBox, (boneWidth, boneHeight))
glowingBone=pygame.transform.scale(glowingArea, (600, 150))
boneHappened=False

#After Success
firstSuccess=True
successText=["When you succeed a word will appear.", "It will be either 'perfect!', 'great' or 'ok'", "depending on how fast you were", "If you fail to hit it in time it will say 'miss :('"]
successWidth=570
successHeight=200
textBoxSuccess=pygame.transform.scale(textBox, (successWidth, successHeight))
glowingSuccess=pygame.transform.scale(glowingArea, (300, 300))
successHappened=False

#Streak more than 1.05x
firstStreak=True
streakText=["If you succeed in hitting it in time your streak will increase", "However if you miss one it goes back to 0.", "A higher streak means more points so try to keep it"]
streakWidth=720
streakHeight=150
textBoxStreak=pygame.transform.scale(textBox, (streakWidth, streakHeight))
glowingStreak=pygame.transform.scale(glowingArea, (300, 300))
streakHappened=False

#First Done Screen
firstDoneScreen=True
doneText=["Congratulations on finishing", "the tutorial song! This shows you your", "final score as well as some stats", "Click on the shop button", "to continue the tutorial"]
doneWidth=520
doneHeight=130
textBoxDone1=pygame.transform.scale(textBox, (doneWidth, doneHeight))
glowingDone1=pygame.transform.scale(glowingArea, (startWidth, startHeight))
doneWidth2=320
doneHeight2=120
textBoxDone2=pygame.transform.scale(textBox, (doneWidth2, doneHeight2))
glowingDone2=pygame.transform.scale(glowingArea, (startWidth, startHeight))
doneHappened=False

#first time in the shop
#separating it
firstShopTime=True
shop1Text=["The xylophone sound effect might get a little boring", "so here's a full shop of new sounds!"]
shopX1=100
shopY1=100
shop1Width=650
shop1Height=110
textBoxShop1=pygame.transform.scale(textBox, (shop1Width, shop1Height))
glowingShop1=pygame.transform.scale(glowingArea, (startWidth, startHeight))
locations1=[]
for i in range(len(shop1Text)):
    num=i*30-(len(shop1Text)-1)*15
    locations1.append(num)

#currency 
shop2Text=["The currency in this shop is the", "number of perfects you've hit", "See your balance over here!"]
shopX2=470
shopY2=50
shop2Width=400
shop2Height=150
textBoxShop2=pygame.transform.scale(textBox, (shop2Width, shop2Height))
glowingShop2=pygame.transform.scale(glowingArea, (startWidth, startHeight))
locations2=[]
for i in range(len(shop2Text)):
    num=i*30-(len(shop2Text)-1)*15
    locations2.append(num)

#listening
shop3Text=["Click on the sound effect", "to hear what they sound like"]
shopX3=100
shopY3=100
shop3Width=350
shop3Height=110
textBoxShop3=pygame.transform.scale(textBox, (shop3Width, shop3Height))
glowingShop3=pygame.transform.scale(glowingArea, (startWidth, startHeight))
locations3=[]
for i in range(len(shop3Text)):
    num=i*30-(len(shop3Text)-1)*15
    locations3.append(num-10)

#buying
shop4Text=["When you find one you like,", "hold shift and click on it again to buy it.", "This one is free"]
shopX4=10
shopY4=80
shop4Width=500
shop4Height=150
textBoxShop4=pygame.transform.scale(textBox, (shop4Width, shop4Height))
glowingShop4=pygame.transform.scale(glowingArea, (230, 230))
locations4=[]
for i in range(len(shop4Text)):
    num=i*30-(len(shop4Text)-1)*15
    locations4.append(num)

#moving on
shop5Text=["Return to the intro screen", "to play with them", "or buy another"]
shopX5=10
shopY5=65
shop5Width=350
shop5Height=120
textBoxShop5=pygame.transform.scale(textBox, (shop5Width, shop5Height))
glowingShop5=pygame.transform.scale(glowingArea, (startWidth, startHeight))
locations5=[]
for i in range(len(shop5Text)):
    num=i*30-(len(shop5Text)-1)*15
    locations5.append(num)

#which shops have happened
shopsHappened=[False, False, False, False, False]

xs=[shopX1, shopX2, shopX3, shopX4, shopX5]
ys=[shopY1, shopY2, shopY3, shopY4, shopY5]
widths=[shop1Width, shop2Width, shop3Width, shop4Width, shop5Width]
heights=[shop1Height, shop2Height, shop3Height, shop4Height, shop5Height]
textBoxes=[textBoxShop1, textBoxShop2, textBoxShop3, textBoxShop4, textBoxShop5]
texts=[shop1Text, shop2Text, shop3Text, shop4Text, shop5Text]
locations=[locations1, locations2, locations3, locations4, locations5]
buttonXs=[shopX1+shop1Width-80, shopX2+shop2Width-80, shopX3+shop3Width-80, shopX4+shop4Width-80, shopX5+shop5Width-73]
buttonYs=[shopY1+60, shopY2+110, shopY3+70, shopY4+100, shopY5+75]


#first time after having bought something from the shop
firstBoughtSound=True
soundHappened=False

#the different texts
soundText1=["Now that you've bought some sound effects", "click space to flip through them"]
soundX1=200
soundY1=400
soundWidth1=550
soundHeight1=80
textBoxSound1=pygame.transform.scale(textBox, (soundWidth1, soundHeight1))
glowingSound1=pygame.transform.scale(glowingArea, (startWidth, startHeight))
soundLocations1=[]
for i in range(len(soundText1)):
    num=i*30-(len(soundText1)-1)*15
    soundLocations1.append(num)
buttonX1=soundX1+soundWidth1-80
buttonY1=soundY1+40

#showing where to see it
soundText2=["It'll show up over here", "which one you are using"]
soundX2=580
soundY2=80
soundWidth2=320
soundHeight2=110
textBoxSound2=pygame.transform.scale(textBox, (soundWidth2, soundHeight2))
glowingSound2=pygame.transform.scale(glowingArea, (startWidth, startHeight))
soundLocations2=[]
for i in range(len(soundText2)):
    num=i*30-(len(soundText2)-1)*15
    soundLocations2.append(num-15)
buttonX2=soundX2+soundWidth2-80
buttonY2=soundY2+65

#telling them to play
soundText3=["Now you can play this xylophone or", "start an actual level to hear them.", "Have fun!"]
soundX3=400
soundY3=200
soundWidth3=450
soundHeight3=130
textBoxSound3=pygame.transform.scale(textBox, (soundWidth3, soundHeight3))
glowingSound3=pygame.transform.scale(glowingArea, (startWidth, startHeight))
soundLocations3=[]
for i in range(len(soundText3)):
    num=i*30-(len(soundText3)-1)*15
    soundLocations3.append(num)
buttonX3=soundX3+soundWidth3-80
buttonY3=soundY3+80

soundsHappened=[False, False, False]

xs2=[soundX1, soundX2, soundX3]
ys2=[soundY1, soundY2, soundY3]
widths2=[soundWidth1, soundWidth2, soundWidth3]
heights2=[soundHeight1, soundHeight2, soundHeight3]
textBoxes2=[textBoxSound1, textBoxSound2, textBoxSound3]
texts2=[soundText1, soundText2, soundText3]
locations2=[soundLocations1, soundLocations2, soundLocations3]
buttonXs2=[buttonX1, buttonX2, buttonX3]
buttonYs2=[buttonY1, buttonY2, buttonY3]



newHighScore=False
numPerfects=[]

#quit button
quitButton=classes.Buttons(5, 5, 100, 50, const.RED, const.DARK_RED, "BACK", "none")
shopButton=classes.Buttons(const.WIDTH-105, 35, 100, 50, const.BLUE, const.DARK_BLUE, "SHOP", "none")
cheatButton=classes.Buttons(const.WIDTH-5, const.HEIGHT-5, 100, 50, const.LIGHT_MAGENTA, const.MAGENTA, "", "", "", False)

#
timePaused=0
pauseStarted=None
