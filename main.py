import pygame
import sys
from constants import SCREEN_WIDTH
from constants import SCREEN_HEIGHT
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
from shot import Shot

def main():
    print("Starting Asteroids with pygame version: 2.6.1")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    pygame.time.Clock()
    dt = 0
    clock = pygame.time.Clock()

    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT /2

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)

    player = Player(x, y)
    field = AsteroidField()

    while True:
        # log game state in the logger
        log_state()
        # Exit the game when the close button is hit.
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        # fill the background with "black"
        screen.fill("black")

        # draw and update items to the screen and display them in time with the game (dt).
        for player_ship in drawable:
            player_ship.draw(screen)

        #Check for collisions with asteroids
        for space_rock in asteroids:
            #print(f"in main: player position: {(id(player.position))}")
            #print(f"in main: asteroid position: {(id(asteroid.position))}")
            collide = player.collides_with(space_rock)
            if collide == True:
                log_event("player_hit")
                print("Game Over!")
                sys.exit()

        for bullet in shots:
            bullet.draw(screen)
        
        for space_rock in asteroids:
            for bullet in shots:
                hit = bullet.collides_with(space_rock)
                if hit:
                    log_event("asteroid_shot")
                    pygame.sprite.Sprite.kill(bullet)
                    space_rock.split()

        updatable.update(dt)
        pygame.display.flip()        
        dt = clock.tick(60)/1000
        
            
        
        

         



if __name__ == "__main__":
    main()
