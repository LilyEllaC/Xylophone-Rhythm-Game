import pygame
import constants as const
import utilities as util




# xylophone keys
class XyloKeys:
    def __init__(self, note, noteNum, colour1, colour2, xPos, width):
        #assigning inside variables to incoming variables
        self.note=note
        self.noteNum=noteNum
        self.colour1=colour1
        self.colour2=colour2
        self.x=xPos
        self.width = width

        #variables that are constant for all keys
        self.colour=self.colour1
        self.height = 50
        self.y=const.HEIGHT-(self.height+25)

        #actual rectangle shape
        self.rect=pygame.Rect(self.x, self.y, self.width, self.height)

    def draw(self):
        #drawing it to screen with an outline
        pygame.draw.rect(const.SCREEN, self.colour, self.rect)
        pygame.draw.rect(const.SCREEN, const.BLACK, self.rect, 5)
        util.toScreen2(self.note, self.noteNum, const.FONT20, const.BLACK, self.x+self.width//2, self.y+self.height//2)