import pygame,sys
from pygame.locals import QUIT


pygame.init()

screen= pygame.display.set_mode((500,500))
pygame.display.set_caption("My Screen")

screen.fill("blue")


while True:
    pygame.draw.rect(screen,"red",(100,100,50,50))
    pygame.draw.circle(screen,"red",(300,10),50)
    pygame.draw.line(screen,"red",(100,100),(300,300),10)
    pygame.draw.line(screen,"red",(50,250),(100,100),5)
    pygame.draw.circle(screen,"red",(10,100),7)
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()
    pygame.display.update()
