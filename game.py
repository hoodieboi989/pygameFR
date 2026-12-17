import pygame 
import random

pygame.init()

SCW = 1500
SCH = 1048

font = pygame.font.Font(None, 40)

screen = pygame.display.set_mode((SCW,SCH))
screenrect = pygame.Rect((0,0,SCW,SCH))
rate = pygame.time.Clock()
player1 = pygame.Rect((300, 250, 60, 60))
player2 = pygame.Rect((1200, 250, 60, 60))
p1Alive = True
p2Alive = True
p1Points = 0
p2Points = 0

run = True
while run:
        key = pygame.key.get_pressed()
        screen.fill((0,0,0))

        if p1Alive:
                if key[pygame.K_a] == True:
                        player1.move_ip(-1, 0)
                if key[pygame.K_d] == True:
                        player1.move_ip(1, 0)
                if key[pygame.K_w] == True:
                        player1.move_ip(0, -1)
                if key[pygame.K_s] == True:
                        player1.move_ip(0, 1)   

                if (player1.left <=0 or player1.right >= SCW or player1.top <= 0 or player1.bottom >= SCH):
                        p1Alive = False
                        p2Points += 1

                else:
                        pygame.draw.rect(screen, (200,30,10), player1)

        if p2Alive:

                if key[pygame.K_LEFT] == True:
                        player2.move_ip(-1, 0)
                if key[pygame.K_RIGHT] == True:
                        player2.move_ip(1, 0)
                if key[pygame.K_UP] == True:
                        player2.move_ip(0, -1)
                if key[pygame.K_DOWN] == True:
                        player2.move_ip(0, 1)

                if (player2.left <=0 or player2.right >= SCW or player2.top <= 0 or player2.bottom >= SCH):
                        p2Alive = False
                        p1Points += 1

                else:
                        pygame.draw.rect(screen, (10,30,200), player2)

        if key[pygame.K_r]:
                if p1Alive == False:
                        player1 = pygame.Rect((300, 250, 60, 60))
                        pygame.draw.rect(screen, (200,30,10), player1)
                        p1Alive = True
        if key[pygame.K_RSHIFT]:
                if p2Alive == False:
                        player2 = pygame.Rect((1200, 250, 60, 60))
                        pygame.draw.rect(screen, (10,30,200), player2)
                        p2Alive = True


        if player1.colliderect(player2) == True and key[pygame.K_a]:
                player1.move_ip(75,0)
                player2.move_ip(-75,0)
        elif player1.colliderect(player2) == True and key[pygame.K_d]:
                player1.move_ip(-75,0)
                player2.move_ip(75,0)
        elif player1.colliderect(player2) == True and key[pygame.K_w]:
                player1.move_ip(0,75)
                player2.move_ip(0,-75)
        elif player1.colliderect(player2) == True and key[pygame.K_s]:
                player1.move_ip(0,-75)
                player2.move_ip(0,75)
        elif player2.colliderect(player1) == True and key[pygame.K_LEFT]:
                player2.move_ip(75,0)
                player1.move_ip(-75,0)
        elif player2.colliderect(player1) == True and key[pygame.K_RIGHT]:
                player2.move_ip(-75,0)
                player1.move_ip(75,0)            
        elif player2.colliderect(player1) == True and key[pygame.K_UP]:
                player2.move_ip(0,75)
                player1.move_ip(0,-75)
        elif player2.colliderect(player1) == True and key[pygame.K_DOWN]:
                player2.move_ip(0,-75)
                player1.move_ip(0,75)

        for event in pygame.event.get():
                if event.type == pygame.QUIT:
                        run = False

        p1score = font.render(f"Player 1: {p1Points}", True, (225,225,225))
        p2score = font.render(f"Player 2: {p2Points}", True, (225,225,225))
        screen.blit(p1score,(20,20))
        screen.blit(p2score,(1300,20))
        
        pygame.display.update()
        rate.tick(800)

pygame.quit()
