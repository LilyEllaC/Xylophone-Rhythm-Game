"""Most of the constants in the program"""

import pygame
# pylint: disable=no-member
# pylint: disable=invalid-name

pygame.init()


# game set up
WIDTH, HEIGHT = 900, 600
FPS = 30
FPS_SCALING = 30 / FPS
CLOCK = pygame.time.Clock()
WINDOW_CAPTION = "Rhythm Game"
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption(WINDOW_CAPTION)


#actual sounds
#                        1               2                 3                   4           5             6                   7                      8            9                   0               1               2               3                   4                   5                   6           7               8                   9       
#                       Bb              B               C               D                    Eb                  E               F                  G            AB                  A               BB                  B               C              D              EB                    E                   F               G                   AB                   A
xyloNoisesList=["/Bb4.wav", "/B4.wav", "/C4.wav", "/D4.wav", "/Eb4.wav", "/E4.wav", "/F4.wav", "/G4.wav", "/Ab5.wav", "/A5.wav", "/Bb5.wav", "/B5.wav", "/C5.wav", "/D5.wav", "/Eb5.wav", "/E5.wav", "/F5.wav", "/G5.wav", "/Ab6.wav", "/Ab6.wav"] 
xyloNoisesList=["/Bb4.ogg", "/B4.ogg", "/C4.ogg", "/D4.ogg", "/Eb4.ogg", "/E4.ogg", "/F4.ogg", "/G4.ogg", "/Ab5.ogg", "/A5.ogg", "/Bb5.ogg", "/B5.ogg", "/C5.ogg", "/D5.ogg", "/Eb5.ogg", "/E5.ogg", "/F5.ogg", "/G5.ogg", "/Ab6.ogg", "/Ab6.ogg"] 
xyloIntroNoises=["/Bb4.ogg", "/Eb4.ogg", "/E4.ogg", "/F4.ogg", "/Ab5.ogg", "/A5.ogg", "/B5.ogg"]
soundEffectOrder=["Bb4", "B4", "C4", "D4", "Eb4", "E4", "F4", "G4", "Ab5", "A5", "Bb5", "B5", "C5", "D5", "Eb5", "E5", "F5", "G5", "Ab6", "A6"]
print("noises"+str(len(xyloNoisesList))+   "names"+str(len(soundEffectOrder)))
#                    1       2    3     4     5     6       7     8     9     0       1     2     3     4      5     6     7      8     9      
#xyloNoisesList=["music/lowC.wav", "music/lowD.wav", "music/lowEb.wav", "music/lowEb.wav", "music/lowF.wav", "music/lowG.wav",  "music/lowAb.wav", "music/lowA.wav", "music/lowBb.wav", "music/lowBb.wav", "music/highC.wav", "music/highD.wav", "music/highEb.wav", "music/highEb.wav", "music/highF.wav", "music/highF.wav", "music/highF.wav"]
#soundEffectOrder=["C4", "D4", "Eb4", "E4", "F4", "G4", "Ab5", "A5", "Bb5", "B5", "C5", "D5", "Eb5", "E5", "F5", "G5", "A6"]
effectOptions=["sounds", "barks", "foods", "humanBarks", "meows", "rubberChickens", "squeakyToys"]
effectNames=["Normal", "Dog Barking", "Food Dish", "Barking", "Human Meow", "Chicken", "Squeaky Toys"]

#dealing with the keys
keys=[pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4, pygame.K_5, pygame.K_6, pygame.K_7, pygame.K_8, pygame.K_9]
otherKeys=[pygame.K_a, pygame.K_s, pygame.K_d, pygame.K_f, pygame.K_j, pygame.K_k, pygame.K_l, pygame.K_SEMICOLON, pygame.K_QUOTE]
otherKeysNames=["A", "S", "D", "F", "J", "K", "L", ";"]
#words for how on time the hit is
wordScores=["miss :(", "ok", "great", "perfect!"]

#background images
BACKGROUND=pygame.image.load("rainbowBackdrop.svg")
BACKGROUND=pygame.transform.scale(BACKGROUND, (WIDTH, HEIGHT))

# colours
LIGHT_RED = (255, 92, 92)
RED = (255, 0, 0)
DARK_RED = (137, 0, 0)
LIGHT_ORANGE = (255, 180, 92)
ORANGE = (255, 137, 0)
DARK_ORANGE = (137, 68, 0)
LIGHT_YELLOW = (255,255, 171)
YELLOW = (255, 255, 0)
DARK_YELLOW = (137, 137, 0)
LIGHT_GREEN = (125, 255, 125)
GREEN = (0, 230, 15)
DARK_GREEN = (0, 150, 0)
LIGHT_TEAL = (118, 243, 210)
TEAL = (0, 160, 160)
DARK_TEAL = (0, 120, 120)
LIGHT_BLUE = (0, 230, 255)
LIGHTISH_BLUE = (65, 140, 245)
OTHER_BLUE = (80, 70, 245)
BLUE = (0, 0, 255)
DARK_BLUE = (0, 0, 170)
LIGHT_PURPLE = (218, 129, 255)
PURPLE = (179, 0, 255)
DARK_PURPLE = (100, 0, 150)
LIGHT_MAGENTA = (255, 159, 255)
MAGENTA = (255, 0, 255)
DARK_MAGENTA = (182, 0, 182)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
LIGHT_GRAY = (200, 200, 200)
GRAY = (147, 147, 147)
DARK_GRAY = (100, 100, 100)
LIGHT_RED = (210, 76, 76)


COLOUROPTIONS=[LIGHT_RED, RED, LIGHT_ORANGE, ORANGE, LIGHT_YELLOW, YELLOW, LIGHT_GREEN, GREEN, LIGHT_TEAL, TEAL, LIGHT_BLUE, LIGHTISH_BLUE, OTHER_BLUE, BLUE, LIGHT_PURPLE, PURPLE, LIGHT_MAGENTA, MAGENTA]
STREAK_COLOURS=[RED, ORANGE, YELLOW, GREEN, TEAL, BLUE, PURPLE, MAGENTA]


#typing    
pygame.font.init()
FONT_TYPE = None
FONT10 = pygame.font.Font(FONT_TYPE, 10)
FONT15 = pygame.font.Font(FONT_TYPE, 15)
FONT20 = pygame.font.Font(FONT_TYPE, 20)
FONT25 = pygame.font.Font(FONT_TYPE, 25)
FONT30 = pygame.font.Font(FONT_TYPE, 30)
FONT35 = pygame.font.Font(FONT_TYPE, 35)
FONT40 = pygame.font.Font(FONT_TYPE, 40)
FONT45 = pygame.font.Font(FONT_TYPE, 45)
FONT50 = pygame.font.Font(FONT_TYPE, 50)
FONT55 = pygame.font.Font(FONT_TYPE, 55)
FONT60 = pygame.font.Font(FONT_TYPE, 60)
FONT75 = pygame.font.Font(FONT_TYPE, 75)
FONT150 = pygame.font.Font(FONT_TYPE, 150)
FONT200 = pygame.font.Font(FONT_TYPE, 200)

FONTS = [FONT150, FONT10, FONT15, FONT20, FONT25, FONT30, FONT35, FONT40, FONT45, FONT50, FONT55, FONT60]
