import pygame
pygame.init()

HEIGHT = 600
WIDTH = 600
TITLE = "Match the Games"

screen = pygame.display.set_mode((HEIGHT,WIDTH))
pygame.display.set_caption(TITLE)

candycrush = pygame.image.load("candycrush.jpg")
ludo = pygame.image.load("ludo.png")
subwaysurfers = pygame.image.load("subwaysurfers.png")
templerun = pygame.image.load("templerun.png")
font = pygame.font.SysFont("ariel",30)



run = True
while run == True :
    screen.blit(candycrush,(100,50))
    screen.blit(ludo,(100,200))
    screen.blit(subwaysurfers,(100,350))
    screen.blit(templerun,(100,500))
    text1 = font.render("ludo",False,"white")
    screen.blit(text1,(400,50))
    text2 = font.render("temple run",False,"white")
    screen.blit(text2,(400,200))
    text3 = font.render("candy crush",False,"white")
    screen.blit(text3,(400,350))
    text4 = font.render("subway surfers",False,"white")
    screen.blit(text4,(400,500))
    for event in pygame.event.get():
        if event.type == pygame.QUIT :
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN :
            mousepos = pygame.mouse.get_pos()
            pygame.draw.circle(screen,"gray",(mousepos),20)
        if event.type == pygame.MOUSEBUTTONUP :
            mousepos2 = pygame.mouse.get_pos()
            pygame.draw.circle(screen,"gray",(mousepos2),20)
            pygame.draw.line(screen,"white",(mousepos),(mousepos2))    
            


    pygame.display.update()

