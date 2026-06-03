import pygame
pygame.init()
window = pygame.display.set_mode((400,300))

window.fill((225,225,225))

Green = (0,225,0)
pygame.draw.circle(window,Green,(300,300),50)
pygame.draw.circle(window,Green,(100,100),50,3)
pygame.display.update()
done = True
while done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done =False

    pygame.display.flip()   
pygame.quit()     