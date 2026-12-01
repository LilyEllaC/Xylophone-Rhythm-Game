import pygame
import constants as const
import utilities as util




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

        
class DropBone:
    def __init__(self, music, tempo):
        self.music

class Music:
    def __init__ (self, musicFile):

        self.music=[]
        
        #get the info from the file
        with open(musicFile, "r", encoding="utf-8") as file:
            for line in file:
                self.music.append(line.strip())

        self.tempo=self.music[0]
        self.notes=self.music[1]
        self.music=self.music[3:]

        self.time=pygame.time.get_ticks()
        self.barNum=0
        self.halfBeatNum=1

        #go from frames per s to frames per half beat
        self.FPB=const.FPS*60/(self.tempo*2)
        print(self.FPB)

    def dropBones(self, bones):
        #check if the current time is a beat
        if pygame.time.get_ticks%self.FPB:
            #make the beat number go up one
            self.halfBeatNum+=1
            if self.halfBeatNum==9:
                self.halfBeatNum=1
                self.barNum+=1




                

        



