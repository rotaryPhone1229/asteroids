import pygame
from constants import SCREEN_WIDTH, SCREEN_HEIGHT
from logger import log_state, log_event
import player
import asteroid
import asteroidfield
import shot
import sys

def main():
    print("Starting Asteroids with pygame version: (%s)" % pygame.version.ver)
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")    
    pygame.init()
    game_time = pygame.time.Clock()
    dt = 0
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    black = (0,0,0)
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    player.Player.containers = (updatable, drawable)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    asteroidfield.AsteroidField.containers = (updatable)
    shot.Shot.containers = (shots, drawable, updatable)
    field1 = asteroidfield.AsteroidField()
    player1 = player.Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill(black)
        updatable.update(dt)
        for thing in asteroids:
            if player1.collides_with(thing) == True:
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            for bullet in shots:
                if thing.collides_with(bullet) == True:
                    log_event("asteroid_shot")
                    bullet.kill()
                    thing.split()
        for thing in drawable:
            thing.draw(screen)
        pygame.display.flip()
        dt = game_time.tick(60) / 1000
        #print(dt)

if __name__ == "__main__":
    main()
