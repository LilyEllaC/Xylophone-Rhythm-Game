import pygame
import asyncio
import constants as const
import gameplay



# important stuff
# pylint: disable=no-member
pygame.init()
running=True
gameState="game"



async def main():
    global running, gameState

    #game loop
    while running:
        #getting it to stop if stopped
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False

        #playing the game
        if gameState=="game":
            gameplay.runGame()


        #end of frame stuff
        pygame.display.flip()
        const.CLOCK.tick(const.FPS)
        await asyncio.sleep(0)
        



if __name__ == "__main__":
    asyncio.run(main())
    pygame.quit()
