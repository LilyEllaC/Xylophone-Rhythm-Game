import pygame
import constants as const
import utilities as util

# pylint: disable=no-member



# xylophone keys
class XyloKeys:
    def __init__(self, note, noteNum, noteKey, colour1, colour2, xPos, width):
        #assigning inside variables to incoming variables
        self.note=note
        self.noteNum=noteNum
        self.key=noteKey
        self.colour1=colour1
        self.colour2=colour2
        self.x=xPos
        self.width = width

        #variables that are constant for all keys
        self.colour=self.colour1
        self.height = 120
        self.y=const.HEIGHT-(self.height+55)
        self.keyHitTime=-100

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
        if key[self.key]:
            self.colour=self.colour2
            self.pawY=self.y
            self.keyHitTime=pygame.time.get_ticks()/1000
        else:
            self.colour=self.colour1
            self.pawY=self.y+self.height


class Bone:
    def __init__(self, xPos, yPos, speed, width):
        #variables
        self.x=xPos
        self.y=yPos
        self.speed=speed
        self.width=width
        self.height=width/3

        self.notePosition=0
        

        #moving stuff
        self.moving=False

        #appearance
        image=pygame.image.load("bone.svg")
        self.image=pygame.transform.scale(image, (self.width, self.height))
        self.rect=self.image.get_rect()
        

    def draw(self):
        const.SCREEN.blit(self.image, (self.x, self.y))

        if self.moving:
            self.move()

    def move(self):
        self.y+=self.speed
        self.rect.y=self.y
        self.rect.x=self.x

    def dropBone(self, location):
        self.moving=True
        self.x=location

class Music:
    def __init__ (self, musicFile):

        self.music=[]
        
        #get the info from the file
        with open(musicFile, "r", encoding="utf-8") as file:
            for line in file:
                self.music.append(line.strip())

        self.tempo=int(self.music[0])
        self.notes=self.music[1]
        self.music=self.music[3:]

        #seperating the music into bar number, note number, and note
        self.barNums=[]
        self.noteNums=[]
        self.noteOrder=[]
        for sound in self.music:
            self.barNums.append(int(sound[:sound.find("-")]))
            self.noteNums.append(int(sound[sound.find("-")+1:sound.find(" ")]))
            sound=sound[sound.find(" ")+1:]
            self.noteOrder.append(sound)
        


        #time stuff
        self.time=pygame.time.get_ticks()
        self.currentBarNum=1
        self.halfBeatNum=1
        self.foundBone=False
        self.notePosition=0

        #bones
        self.bones=[]
        self.boneWidth=100
        self.boneSpeed=5

        #go from frames per s to frames per half beat
        self.FPB=const.FPS*60/(self.tempo*2)
        self.FPB=int(round(self.FPB))
        print(self.FPB)


        #make the keys for that song:
        self.makeKeys()

    def whenToDrop(self):
        #drawing the bones
        for bone in self.bones:
            bone.draw()
        #check if the current time is a beat
        currentTime=pygame.time.get_ticks()
        if (currentTime//const.FPS)%self.FPB==0:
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
                print("found bone")
                self.foundBone=True
                self.notePosition=self.noteNames.index(self.noteOrder[i])
                bone.dropBone(self.positions[self.notePosition])
        if not self.foundBone:
            bone=Bone(0, -100, self.boneSpeed, self.boneWidth)
            self.notePosition=self.noteNames.index(self.noteOrder[i])
            bone.dropBone(self.positions[self.notePosition])
            self.bones.append(bone)
        self.foundBone=False


    def makeKeys(self):
        self.noteNames=[]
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
        self.xyloKeys=[]

        #saving the positions 
        self.positions=[]
    
        for i in range (0,numKeys):
            self.positions.append(i*spacing+width//2)
            self.xyloKeys.append(XyloKeys(self.noteNames[i], str(i+1), keys[i], const.COLOUROPTIONS[i*2], const.COLOUROPTIONS[i*2+1], i*spacing+width//2, width))
    



        


                

        



