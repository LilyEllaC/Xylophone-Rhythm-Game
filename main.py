"""Main file"""

import asyncio
import pygame
import constants as const
import gameplay
import intro



# important stuff
# pylint: disable=no-member
# pylint: disable=invalid-name
pygame.init()
running=True
gameState="intro"


async def main():
    global running, gameState

    #game loop
    while running:
        #getting it to stop if stopped
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False
            if gameState=="intro":
                gameState=intro.checkPresses(event, gameState)

        #playing the game
        if gameState=="game":
            gameplay.runGame()
        elif gameState=="intro":
            intro.showTitleScreen()


        #end of frame stuff
        pygame.display.flip()
        const.CLOCK.tick(const.FPS)
        await asyncio.sleep(0)
        



if __name__ == "__main__":
    asyncio.run(main())
    pygame.quit()
