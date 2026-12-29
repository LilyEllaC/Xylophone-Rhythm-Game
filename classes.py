"""All of the classes that are used in the program"""
import random
import pygame
import constants as const
import utilities as util

# pylint: disable=no-member
# pylint: disable=invalid-name
# pylint: disable=trailing-whitespace

#initiallizing the sound thing for pygame
pygame.mixer.init()
pygame.mixer.set_num_channels(32)

# xylophone keys
class XyloKeys:
    def __init__(self, note, noteNum, noteKey, noteKey2, colour1, colour2, xPos, width, soundFile, folder="sounds", intro=False):
        #assigning inside variables to incoming variables
        self.note=note
        self.noteNum=noteNum
        self.key=noteKey
        self.key2=noteKey2
        self.colour1=colour1
        self.colour2=colour2
        self.x=xPos
        self.width = width
        self.noise=soundFile
        self.folder=folder
        self.intro=intro

        #variables that are constant for all keys
        self.colour=self.colour1
        self.height = 120
        self.y=const.HEIGHT-(self.height+55)
        self.keyHitTime=-100
        self.keyHit=False
        self.timerPerfect=0

        #actual rectangle shape
        self.rect=pygame.Rect(self.x, self.y, self.width, self.height)


        #corresponding paw
        self.pawWidth=width
        self.pawHeight=width*4
        self.pawY=self.y+self.height

        pawImage=pygame.image.load("paw.svg")
        self.paw=pygame.transform.scale(pawImage, (self.pawWidth, self.pawHeight))

        # words that represents the score stuff
        self.scoreWord="hunh?"
        self.wordColour=const.PURPLE
        self.timer=0
        self.placement=self.x

    def draw(self):
        #drawing it to screen with an outline
        pygame.draw.rect(const.SCREEN, self.colour, self.rect)
        pygame.draw.rect(const.SCREEN, const.BLACK, self.rect, 5)
        util.toScreen2(self.note, self.noteNum+"/"+const.otherKeysNames[int(self.noteNum)-1], const.FONT40, const.BLACK, self.x+self.width//2, self.y+self.height//2)

        #paw image
        const.SCREEN.blit(self.paw, (self.x, self.pawY))

        #doing the word score thing
        self.maybeShowWords()

        #checking for a key press
        self.hitKey()

    def hitKey(self):
        key=pygame.key.get_pressed()
        #self.keyHitTime=pygame.time.get_ticks()

        if key[self.key] or key[self.key2] or random.randint(0,10)==15:
            if not self.keyHit:
                self.keyHitTime=pygame.time.get_ticks()
                if self.intro:
                    pygame.mixer.Sound(self.folder+self.noise).play()
            self.keyHit=True
            self.colour=self.colour2
            self.pawY=self.y
        else:
            self.keyHit=False
            self.colour=self.colour1
            self.pawY=self.y+self.height

        #for playing it perfectly
        if self.timerPerfect>0:
            self.timerPerfect-=1/const.CLOCK.get_fps()
            self.colour=self.colour2
            self.pawY=self.y
            print("playing perfectly")


    def sayScore(self, score, maxScore):
        #error checking and creating the variables
        
        # random number that happens when you miss
        if score==-200:
            self.scoreWord="miss :("
            self.wordColour=const.RED
        #the actual options
        elif score<maxScore/2:
            self.scoreWord="ok"
            self.wordColour=const.ORANGE
        elif score<maxScore*3/4:
            self.scoreWord="great"
            self.wordColour=const.YELLOW
        elif score<=maxScore:
            self.scoreWord="perfect!"
            self.wordColour=const.GREEN
        else:
            print("score: "+str(score)+"  maxScore: "+str(maxScore))
        
        self.timer=0.5
        self.placement=self.x+self.width/2+random.randint(-25, 25)

        util.toScreen(self.scoreWord, const.FONT30, self.wordColour, self.placement, self.y-30)

    def maybeShowWords(self):
        if self.timer>0:
            util.toScreen(self.scoreWord, const.FONT30, self.wordColour, self.placement, self.y-30)
            self.timer-=1/const.FPS


class Bone:
    def __init__(self, xPos, yPos, speed, width, time, folder="sounds"):
        #variables
        self.x=xPos
        self.y=yPos
        self.speed=speed
        self.width=width
        self.height=width/2
        self.timeToFall=time
        self.folder=folder
        self.noiseLabel=""

        self.notePosition=0
        self.noise=None
        self.volume=0
        self.playedNote=False

        #moving stuff
        self.moving=False
        self.dropTime=0
        self.predictedLandTime=0
        self.hitTime=0
        self.relatedKey=None
        self.notCollided=True
        self.hit=False

        #appearance
        image=pygame.image.load("bonePlain.svg")
        self.imagePlain=pygame.transform.scale(image, (self.width, self.height))
        image=pygame.image.load("boneGlowing.svg")
        self.imageGlowing=pygame.transform.scale(image, (self.width, self.height))
        self.image=self.imagePlain
        self.rect=self.image.get_rect()
        
    def draw(self, time):
        const.SCREEN.blit(self.image, (self.x, self.y))
        #hitbox
        #pygame.draw.rect(const.SCREEN, const.BLACK, self.rect, 5)


        if self.moving:
            self.move(time)

    def move(self, time):
        #moving 495 pixels in 3 seconds
        self.y+=self.speed*time
        print(str(self.speed)+"time: "+str(time))
        self.rect.y=self.y
        self.rect.x=self.x
        
        if self.speed<0.2:
            print(self.speed)         

    def dropBone(self, location, noise, volume):
        self.moving=True
        self.x=location
        self.rect.x=self.x
        self.rect.y=self.y
        self.hit=False
        self.dropTime=pygame.time.get_ticks()
        self.predictedLandTime=self.dropTime+self.timeToFall
        self.noiseLabel=noise
        self.noise=pygame.mixer.Sound(self.folder+noise)
        self.noise.set_volume(volume)
        self.playedNote=False

    def adjust(self):
        self.moving=False
        self.y=-100
        self.notCollided=True
        self.image=self.imagePlain


class Music:
    def __init__ (self, musicFile, folder="sounds"):

        self.musicFile=musicFile
        self.currentFolder=folder
        self.barNums=[]
        self.noteNums=[]
        self.noteOrder=[]
        self.volumeOrder=[]

        self.tempo=None
        self.notes=None
        self.music=None

        #key stuff
        self.noteNames=[]
        self.xyloKeys=[]
        self.positions=[]
        self.noteNoises=[]
        self.getMusic()
        
        self.playPerfect=False

        #time stuff
        self.time=pygame.time.get_ticks()
        self.previousTime=0
        self.currentBarNum=1
        self.halfBeatNum=1
        self.quarter=0

        self.foundBone=False
        self.notePosition=0

        #score!
        self.score=0
        self.streak=0
        self.maxStreak=0
        self.maxScore=0
        self.highestStreak=0
        self.numHit=0
        self.numPerfect=0


        #bones
        self.bones=[]
        self.boneWidth=100
        self.boneDistance=500 #pixels
        self.boneTime=2000 #milliseconds
        self.boneSpeed=self.boneDistance/self.boneTime

        #go from frames per s to frames per half beat


        self.framesPerHalfBeat=int(const.FPS/((self.tempo/60)*2))
        #print("frames per 1/2 beats"+str(self.framesPerHalfBeat))
        self.frameNum=0
        self.msPerHalfBeat=60000/(2*self.tempo)
        self.msPerHalfBeat=int(round(self.msPerHalfBeat))
        #print("ms per half beat"+str(self.msPerHalfBeat))
        #finding the number of milliseconds a quarter beat is
        self.quarter=(1/self.tempo)*60000/4
        #print("quarter beat in ms: "+str(self.quarter))

    def whenToDrop(self):
        #check if the current time is a beat
        self.previousTime=self.time
        self.time=pygame.time.get_ticks()
        #(self.time)%self.msPerHalfBeat<40 isn't working cause it is hitting the right time on the inbetween numbers
        #dealing with the release time in frames
        self.frameNum+=1
        #making sure that the current frames per half beat isn't 0
        if int(const.CLOCK.get_fps()/((self.tempo/60)*2))!=0: #it is at the start apparently
            self.framesPerHalfBeat=int(const.CLOCK.get_fps()/((self.tempo/60)*2))
        #check if it is a frame where stuff is happening
        if self.frameNum%self.framesPerHalfBeat==0:
            #print("time: "+str(self.time)+"   msPerHalfBeat: "+str(self.msPerHalfBeat)+"   division: "+str(self.time/self.msPerHalfBeat))
            #see if any notes are played on that beat
            for i, barNum in enumerate(self.barNums):
                #find where this is
                if barNum==self.currentBarNum:
                    if self.noteNums[i]==self.halfBeatNum:
                        print(self.noteOrder[i])
                        if self.noteOrder[i]=="DONE" and not self.playPerfect:
                            return "done"
                        if self.noteOrder[i]=="DONE" and self.playPerfect:
                            return "intro"
                        self.dropTheBone(self.bones, i)
                    

            #make the beat number go up one
            self.halfBeatNum+=1
            if self.halfBeatNum==9:
                self.halfBeatNum=1
                self.currentBarNum+=1
        return "game"
        
    def dropTheBone(self, bones:Bone, i):
        #see if there are any bones that aren't moving
        for bone in bones:
            if not bone.moving and bone.playedNote and not self.foundBone:
                #doing stuff to actually drop the bones
                self.foundBone=True
                self.notePosition=self.noteNames.index(self.noteOrder[i][0])
                bone.relatedKey=self.xyloKeys[self.notePosition]
                sound=const.xyloNoisesList[const.soundEffectOrder.index(self.noteOrder[i])]
                bone.dropBone(self.positions[self.notePosition], sound, self.volumeOrder[i])
                break
        if not self.foundBone:
            bone=Bone(0, -100, self.boneSpeed, self.boneWidth, self.boneTime, self.currentFolder)
            self.notePosition=self.noteNames.index(self.noteOrder[i][0])
            sound=const.xyloNoisesList[const.soundEffectOrder.index(self.noteOrder[i])]
            bone.dropBone(self.positions[self.notePosition], sound, self.volumeOrder[i])
            bone.relatedKey=self.xyloKeys[self.notePosition]
            self.bones.append(bone)
        self.foundBone=False

    def boneStuff(self):
        if self.playPerfect:
            self.playPerfectly()
        else:
            #showing the score and streak
            util.toScreen("Score: "+str(round(self.score, 2)), const.FONT30, const.BLACK, const.WIDTH-100, 100)
            if self.streak>0:
                self.maxStreak=len(self.noteOrder)-1
                util.toScreen("x "+str(round(1+0.05*self.streak, 2)), const.FONT30, const.STREAK_COLOURS[round((self.streak/self.maxStreak)/(self.maxStreak/self.maxStreak)*len(const.STREAK_COLOURS))-1], const.WIDTH-50, 120)
            #checking on all of the bones
            for bone in self.bones:

                #calculating movement speed
                timeDifference=self.time-self.previousTime

                #drawing
                bone.draw(timeDifference)

        
                #checking if they hit
                if bone.y>bone.relatedKey.y-bone.height and bone.notCollided:
                    bone.hitTime=pygame.time.get_ticks()
                    bone.notCollided=False
                    bone.image=bone.imageGlowing
                    #checking if the times are close
                    timeDifference=bone.hitTime-bone.relatedKey.keyHitTime

                    #giving the score if they hit too early
                    if timeDifference<self.quarter:
                        #print("fast")
                        thisScore=(self.quarter-timeDifference)/100
                        #streak
                        self.streak+=1
                        if self.streak>self.highestStreak: 
                            self.highestStreak=self.streak
                        self.numHit+=1
                        if thisScore>(self.quarter/100)*3/4: 
                            self.numPerfect+=1
                        self.score+=thisScore*(1+0.05*self.streak)
                        bone.adjust()
                        bone.hit=True
                        bone.relatedKey.sayScore(thisScore, self.quarter/100)
                #check for too slow
                else:
                    if pygame.time.get_ticks()-bone.hitTime>self.quarter and not bone.notCollided:
                        bone.image=bone.imagePlain
                        self.streak=0
                        bone.adjust()
                        bone.relatedKey.sayScore(-200, self.quarter/100)
                #check for slightly slower
                if bone.y>bone.relatedKey.y-bone.height and bone.y<bone.relatedKey.y+bone.height+2:
                    timeDifference=bone.relatedKey.keyHitTime-bone.hitTime
                    if timeDifference<self.quarter and timeDifference>0:
                        #print("slow")
                        thisScore=(self.quarter-timeDifference)/100
                        #streak stuff
                        self.streak+=1
                        if self.streak>self.highestStreak: 
                            self.highestStreak=self.streak
                        self.numHit+=1
                        if thisScore>(self.quarter/100)*3/4: 
                            self.numPerfect+=1
                        self.score+=thisScore*(1+0.05*self.streak)
                        bone.adjust()
                        bone.hit=True
                        bone.relatedKey.sayScore(thisScore, self.quarter/100)
                #just in case something is weird
                elif bone.y>bone.relatedKey.y+bone.height*2:
                    print("error")
                    self.streak=0
                    bone.relatedKey.sayScore(-200, self.quarter/100)
                    bone.adjust()
                #if current time-hit time>mistake time and it hasn't played the note yet and it was hit
                if self.time-bone.hitTime>self.quarter and not bone.playedNote and bone.hit:
                    bone.noise.play()
                    bone.playedNote=True
                    print("playing sound")
                    
    def getMusic(self):
        self.music=[]
        
        #get the info from the file
        with open(self.musicFile, "r", encoding="utf-8") as file:
            for line in file:
                self.music.append(line.strip())

        self.tempo=int(self.music[0])
        self.notes=self.music[1]
        self.music=self.music[3:]

        #seperating the music into bar number, note number, and note
        for sound in self.music:
            self.barNums.append(int(sound[:sound.find("-")]))
            self.noteNums.append(int(sound[sound.find("-")+1:sound.find(" ")]))
            isDone=sound[sound.find(" ")+1:]
            #stopping before it reaches the high score
            if isDone=="DONE":
                self.noteOrder.append(sound[sound.find(" ")+1:])
                break
            #doing this after so I don't have to give the DONE stuff
            self.noteOrder.append(sound[sound.find(" ")+1:sound.find(",")])
            self.volumeOrder.append(float(sound[sound.find(",")+1:]))
        
        #max streak and score
        self.maxStreak=len(self.noteOrder)-2
        print("note order: "+str(len(self.noteOrder))+"   streak: "+str(self.maxStreak))
        if self.musicFile=="jingle_bells.txt":
            self.maxScore=370
        else:
            self.maxScore=((1/self.tempo)*60000/4)*(1+0.05*(self.maxStreak/2))
        print("Max Score: "+str(((1/self.tempo)*60000/4)*(1+0.05*(self.maxStreak/2))))

        #make the keys for that song:
        self.makeKeys()

    def makeKeys(self):
        self.noteNames=["B", "C", "D", "E", "F", "G", "A"]

        #getting all of the sound effects
        for i in range(0, 7):
            self.noteNoises.append(const.xyloIntroNoises[i])


        numKeys=7
        spacing=(const.WIDTH-const.WIDTH//(2*numKeys))//numKeys
        width=spacing*3//4

    
        #saving the positions     
        for i in range (0,numKeys):
            self.positions.append(i*spacing+width//2-10)
            self.xyloKeys.append(XyloKeys(self.noteNames[i], str(i+1), const.keys[i], const.otherKeys[i], const.COLOUROPTIONS[i*2], const.COLOUROPTIONS[i*2+1], i*spacing+width//2, width, self.noteNoises[i]))
    
    def playPerfectly(self):
        util.toScreen("Score: "+str(round(self.score, 2)), const.FONT30, const.BLACK, const.WIDTH-100, 100)
        if self.streak>0:
            self.maxStreak=len(self.noteOrder)-1
            util.toScreen("x "+str(round(1+0.05*self.streak, 2)), const.FONT30, const.STREAK_COLOURS[round((self.streak/self.maxStreak)/(self.maxStreak/self.maxStreak)*len(const.STREAK_COLOURS))-1], const.WIDTH-50, 120)
        for bone in self.bones:
            #checking if they hit
            timeDifference=self.time-self.previousTime
            bone.draw(timeDifference)
            if bone.y>bone.relatedKey.y-bone.height:
                bone.hitTime=pygame.time.get_ticks()
                bone.notCollided=False
                bone.image=bone.imageGlowing
                thisScore=(self.quarter)/100
                #streak
                self.streak+=1
                self.numHit+=1
                self.score+=thisScore*(1+0.05*self.streak)
                bone.adjust()
                bone.hit=True
                bone.relatedKey.timerPerfect=0.07
                bone.relatedKey.sayScore(thisScore, self.quarter/100)
                bone.noise.play()


    


class Buttons:
    def __init__(self, x, y, width, height, colourNorm, colourHovered, text1, song, text2="", wantsOutline=True):
        self.x=x
        self.y=y
        self.width=width
        self.height=height
        self.hoveredOver=False
        self.colourNorm=colourNorm
        self.colourHover=colourHovered
        self.colour=colourNorm
        self.text=text1
        self.text2=text2
        self.song=song
        self.rect=(x, y, width, height)
        self.outline=wantsOutline


    def update(self):
        #checking if te mouse is hovered over it
        mouseX, mouseY=pygame.mouse.get_pos()
        if mouseX>self.x and mouseX<self.x+self.width and mouseY>self.y and mouseY<self.y+self.height:
            self.colour=self.colourHover
            self.hoveredOver=True
        else:
            self.colour=self.colourNorm
            self.hoveredOver=False

    def draw(self):
        pygame.draw.rect(const.SCREEN, self.colour, self.rect)
        if self.outline:
            pygame.draw.rect(const.SCREEN, const.BLACK, self.rect, 5)
        #words on the button
        if self.text2!="":
            util.toScreen2(self.text, self.text2, const.FONT30, const.BLACK, self.x+self.width//2, self.y+self.height//2)
        else:
            util.toScreen(self.text, const.FONT30, const.BLACK, self.x+self.width//2, self.y+self.height//2)
        #checking if the mouse is over it
        self.update()


class ImagedButtons:
    def __init__(self, x, y, width, height, imageNorm, imageHovered):
        self.x=x
        self.y=y
        self.width=width
        self.height=height
        self.hoveredOver=False
        image=pygame.image.load(imageHovered)
        self.imageHovered=pygame.transform.scale(image, (width, height))
        image=pygame.image.load(imageNorm)
        self.imageNormal=pygame.transform.scale(image, (width, height))
        self.image=self.imageNormal

        self.rect=self.image.get_rect()
        self.rect.x=self.x
        self.rect.y=self.y

    def update(self):
        #checking if te mouse is hovered over it
        mouseX, mouseY=pygame.mouse.get_pos()
        if mouseX>self.x and mouseX<self.x+self.width and mouseY>self.y and mouseY<self.y+self.height:
            self.image=self.imageHovered
            self.hoveredOver=True
        else:
            self.image=self.imageNormal
            self.hoveredOver=False

    def draw(self):
        const.SCREEN.blit(self.image, (self.x, self.y))
        self.update()
