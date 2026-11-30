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
        else:
            self.colour=self.colour1
            self.pawY=self.y+self.height

