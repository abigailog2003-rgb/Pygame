
import pygame


pygame.init()

screen = pygame.display.set_mode((500, 500))
clock = pygame.time.Clock()

done = False
while not done:
  for event in pygame.event.get():
    if event.type == pygame.QUIT:
      done = True

  screen.fill((58, 58, 58))
  pygame.display.flip()
  clock.tick(60)

pygame.quit()
       
