import pygame
pygame.init()
screenwidth = 500
screenheight = 400
window = pygame.display.set_mode((screenwidth,screenheight))
pygame.display.set_caption("Cat on a mission!!")
bg = pygame.transform.scale(pygame.image.load("cloud.jpg").convert(),(screenwidth,screenheight))

cat = pygame.transform.scale(pygame.image.load("cat.png").convert_alpha(),(200,200))
catrec = cat.get_rect(center = (screenwidth//2 , screenheight/2-50))
text = pygame.font.Font(None,40).render("Cat on a Mission!!",True,pygame.Color("black"))

textrect = text.get_rect(center = (screenwidth//2 , screenheight/2+100))
clock = pygame.time.Clock()
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
    window.blit(bg,(0,0))
    window.blit(cat,catrec)
    window.blit(text,textrect)
    pygame.display.flip()
    clock.tick(30)
