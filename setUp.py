import pygame
import classes
import constants as const
import utilities as util
# pylint: disable=no-member


notes=["Bb", "C", "D", "Eb", "F", "G", "A", "Bb", "C"]





#creating the xylophone keys
def makeMusic():
    music=classes.Music("moves_like_jagger_music.txt")
    return music
    
    
    
    
    
    
#    numKeys=len(noteNames)
 #   keys=[pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4, pygame.K_5, pygame.K_6, pygame.K_7, pygame.K_8, pygame.K_9]
  #  spacing=(const.WIDTH-const.WIDTH//(2*numKeys))//numKeys
   # width=spacing*3//4
    #xyloKeys=[]

 #   for i in range (0,numKeys):
  #      xyloKeys.append(classes.XyloKeys(notes[i], str(i+1), keys const.COLOUROPTIONS[i*2], const.COLOUROPTIONS[i*2+1], i*spacing+width//2, width))

   # return xyloKeys