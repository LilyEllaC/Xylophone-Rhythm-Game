import random
import numpy as np
import pygame
import constants as const
import utilities as util

# pylint: disable=no-member

#part of the sound AI CODE
# 1. Initialize the mixer (44.1 kHz, 16-bit signed, mono)
sample_rate = 44100
pygame.mixer.init(frequency=sample_rate, size=-16, channels=1)


# xylophone keys
class XyloKeys:
    def __init__(self, note, noteNum, noteKey, colour1, colour2, xPos, width, frequency):
        #assigning inside variables to incoming variables
        self.note=note
        self.noteNum=noteNum
        self.key=noteKey
        self.colour1=colour1
        self.colour2=colour2
        self.x=xPos
        self.width = width
        self.frequency=frequency

        #variables that are constant for all keys
        self.colour=self.colour1
        self.height = 120
        self.y=const.HEIGHT-(self.height+55)
        self.keyHitTime=-100
        self.keyHit=False

        #actual rectangle shape
        self.rect=pygame.Rect(self.x, self.y, self.width, self.height)


        #corresponding paw
        self.pawWidth=width
        self.pawHeight=width*4
        self.pawY=self.y+self.height

        pawImage=pygame.image.load("paw.svg")
        self.paw=pygame.transform.scale(pawImage, (self.pawWidth, self.pawHeight))

    def draw(self):
        #drawing it to screen with an outline
        pygame.draw.rect(const.SCREEN, self.colour, self.rect)
        pygame.draw.rect(const.SCREEN, const.BLACK, self.rect, 5)
        util.toScreen2(self.note, self.noteNum, const.FONT40, const.BLACK, self.x+self.width//2, self.y+self.height//2)

        #paw image
        const.SCREEN.blit(self.paw, (self.x, self.pawY))

        #checking for a key press
        self.hitKey()

    def hitKey(self):
        key=pygame.key.get_pressed()
        #self.keyHitTime=pygame.time.get_ticks()

        if key[self.key] or random.randint(0,0)==5:
            if not self.keyHit:
                self.keyHitTime=pygame.time.get_ticks()
            self.keyHit=True
            self.colour=self.colour2
            self.pawY=self.y
        else:
            self.keyHit=False
            self.colour=self.colour1
            self.pawY=self.y+self.height


class Bone:
    def __init__(self, xPos, yPos, speed, width, time):
        #variables
        self.x=xPos
        self.y=yPos
        self.speed=speed
        self.width=width
        self.height=width/2
        self.timeToFall=time

        self.notePosition=0
        

        #moving stuff
        self.moving=False
        self.dropTime=0
        self.predictedLandTime=0
        self.hitTime=0
        self.relatedKey=None
        self.notCollided=True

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
        self.rect.y=self.y
        self.rect.x=self.x
        
        if self.speed<0.2:
            print(self.speed)
            

    def dropBone(self, location):
        self.moving=True
        self.x=location
        self.rect.x=self.x
        self.rect.y=self.y
        self.dropTime=pygame.time.get_ticks()
        self.predictedLandTime=self.dropTime+self.timeToFall

    def adjust(self, score):
        self.moving=False
        self.y=-100
        self.notCollided=True
        self.image=self.imagePlain


class Music:
    def __init__ (self, musicFile):

        self.musicFile=musicFile
        self.barNums=[]
        self.noteNums=[]
        self.noteOrder=[]

        self.tempo=None
        self.notes=None
        self.music=None

        #key stuff
        self.noteNames=[]
        self.xyloKeys=[]
        self.positions=[]
        self.noteFrequencies=[]
        self.getMusic()
        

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


        #bones
        self.bones=[]
        self.boneWidth=100
        self.boneDistance=500 #pixels
        self.boneTime=2000 #milliseconds
        self.boneSpeed=self.boneDistance/self.boneTime

        #go from frames per s to frames per half beat

        # slowing down the tempo
        self.tempo/=2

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
                        self.dropTheBone(self.bones, i)
                    

            #make the beat number go up one
            self.halfBeatNum+=1
            if self.halfBeatNum==9:
                self.halfBeatNum=1
                self.currentBarNum+=1
        
    def dropTheBone(self, bones, i):
        #see if there are any bones that aren't moving
        for bone in bones:
            if not bone.moving and not self.foundBone:
                #doing stuff to actually drop the bones
                self.foundBone=True
                self.notePosition=self.noteNames.index(self.noteOrder[i])
                bone.dropBone(self.positions[self.notePosition])
                break
        if not self.foundBone:
            bone=Bone(0, -100, self.boneSpeed, self.boneWidth, self.boneTime)
            self.notePosition=self.noteNames.index(self.noteOrder[i])
            bone.dropBone(self.positions[self.notePosition])
            bone.relatedKey=self.xyloKeys[self.notePosition]
            self.bones.append(bone)
        self.foundBone=False

    def boneStuff(self):

        util.toScreen("Score: "+str(round(self.score)), const.FONT30, const.BLACK, const.WIDTH-100, 100)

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
                print("time: "+str(timeDifference)+"   quarter length: "+str(self.quarter))
                if timeDifference<self.quarter:
                    print("fast")
                    self.playPitch(bone.relatedKey.frequency, 0.2, 0.5)
                    #print("frequency: "+str(bone.relatedKey.frequency)+"   note: "+str(bone.relatedKey.note))
                    thisScore=(self.quarter-timeDifference)/100
                    self.score+=thisScore
                    bone.adjust(thisScore)
            #check for too slow
            else:
                print("time: "+str(pygame.time.get_ticks())+"   time-bone time: "+str(pygame.time.get_ticks()-bone.hitTime)+"    quarter: "+str(self.quarter))
                if pygame.time.get_ticks()-bone.hitTime>self.quarter and not bone.notCollided:
                    bone.image=bone.imagePlain
                    bone.adjust(200)
            #check for slightly slower
            if bone.y>bone.relatedKey.y-bone.height and bone.y<bone.relatedKey.y+bone.height+2:
                timeDifference=bone.relatedKey.keyHitTime-bone.hitTime
                if timeDifference<self.quarter and timeDifference>0:
                    #print("slow")
                    self.playPitch(bone.relatedKey.frequency, 0.2, 0.5)
                    thisScore=(self.quarter-timeDifference)/100
                    self.score+=thisScore
                    bone.adjust(thisScore)
            #just in case something is weird
            elif bone.y>bone.relatedKey.y+bone.height*2:
                #print("really slow")
                bone.adjust(200)
            #error checking
                    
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
            sound=sound[sound.find(" ")+1:]
            self.noteOrder.append(sound)
        
        

        #make the keys for that song:
        self.makeKeys()

    def makeKeys(self):
        while self.notes.find(" ")!=-1:
            self.noteNames.append(self.notes[:self.notes.find(" ")])
            self.notes=self.notes[self.notes.find(" ")+1:]
            print(self.notes, self.noteNames)
        self.noteNames.append(self.notes)
        print("number of notes: ", len(self.noteNames))
        print(self.noteNames)
        
        numKeys=len(self.noteNames)
        keys=[pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4, pygame.K_5, pygame.K_6, pygame.K_7, pygame.K_8, pygame.K_9]
        spacing=(const.WIDTH-const.WIDTH//(2*numKeys))//numKeys
        width=spacing*3//4

        #hard coded in for now
        self.noteFrequencies=[261.63, 293.66, 349.23, 392.00, 440.00, 523.25, 587.33]


        #saving the positions     
        for i in range (0,numKeys):
            self.positions.append(i*spacing+width//2)
            self.xyloKeys.append(XyloKeys(self.noteNames[i], str(i+1), keys[i], const.COLOUROPTIONS[i*2], const.COLOUROPTIONS[i*2+1], i*spacing+width//2, width, self.noteFrequencies[i]))
    
    #AI CODE UNTIL I RECORD THE SOUNDS
    def playPitch(self, frequency, duration_sec=1.0, volume=0.5):
        # Generate time points
        t = np.linspace(0, duration_sec, int(sample_rate * duration_sec), endpoint=False)

        # Generate a sine wave and scale to 16-bit integer range
        wave = np.sin(2 * np.pi * frequency * t)
        audio = (wave * volume * 32767).astype(np.int16)
        audio=np.column_stack((audio, audio))

        # Convert array to a Pygame Sound and play it
        sound = pygame.sndarray.make_sound(audio)
        sound.play()

        # Keep script alive while the sound plays
        pygame.time.wait(int(duration_sec * 1000))  
