"""Main file"""

import asyncio
import pygame
import constants as const
import utilities as util
import gameplay
import intro
import tutorial
import end
import shop
import tutorialEnd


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
                print("real gameState: "+gameState)
            elif gameState=="game":
                gameState=gameplay.checkPresses(event)
            elif gameState=="done":
                gameState=end.checkPresses(event)
            elif gameState=="shop":
                gameState=shop.checkPresses(event)
            elif gameState=="tutorial":
                gameState=tutorial.checkPresses(event)
            elif gameState=="doneTutorial":
                gameState=tutorialEnd.checkPresses(event)


        #playing the game
        print("actual real gamestate? "+gameState)
        if gameState=="game":
            gameState=gameplay.runGame()
        elif gameState=="intro":
            intro.showTitleScreen()
        elif gameState=="done":
            end.showEnd()
        elif gameState=="shop":
            shop.showShop()
        elif gameState=="tutorial":
            gameState=tutorial.playTutorial()
        elif gameState=="doneTutorial":
            tutorialEnd.showEnd()
        else: #error checking
            util.toScreen("ERROR", const.FONT200, const.BLACK, const.WIDTH//2, const.HEIGHT//2)


        #end of frame stuff
        pygame.display.flip()
        const.CLOCK.tick(const.FPS)
        await asyncio.sleep(0)
        



if __name__ == "__main__":
    asyncio.run(main())
    pygame.quit()
