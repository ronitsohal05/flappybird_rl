import pygame
import random

from objects.bird import Bird
from objects.pipe import Pipe

pygame.init()

SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
FPS = 60

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)

def reset_game():
    bird = Bird(50, SCREEN_HEIGHT // 2)
    pipes = []
    score = 0
    pipe_timer = 0
    done = False
    return bird, pipes, score, pipe_timer, done

bird, pipes, score, pipe_timer, done = reset_game()

running = True
while running:
    clock.tick(FPS)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE and not done:
                bird.flap()
            elif event.key == pygame.K_r and done:
                bird, pipes, score, pipe_timer, done = reset_game()
    
    if not done:
        bird.update()

        pipe_timer += 1
        if pipe_timer >= 90:
            gap_y = random.randint(150, SCREEN_HEIGHT - 150)
            pipes.append(Pipe(SCREEN_WIDTH, gap_y))
            pipe_timer = 0
        
        for pipe in pipes:
            pipe.update()
        
        # Check for collisions
        bird_rect = bird.get_rect()
        for pipe in pipes:
            if bird_rect.colliderect(pipe.get_upper_rect()) or bird_rect.colliderect(pipe.get_lower_rect(SCREEN_HEIGHT)):
                done = True
                break
        
        # Check if bird goes off screen
        if bird.y < 0 or bird.y > SCREEN_HEIGHT:
            done = True
        
        # Update score and remove passed pipes
        for pipe in pipes:
            if not pipe.passed and pipe.x + pipe.width < bird.x:
                score += 1
                pipe.passed = True
        
        pipes = [pipe for pipe in pipes if pipe.x + pipe.width > 0]

        screen.fill((135, 206, 235))  # Sky blue background

        pygame.draw.rect(screen, (255, 255, 0), bird.get_rect())

        for pipe in pipes:
            pygame.draw.rect(screen, (0, 200, 0), pipe.get_upper_rect())
            pygame.draw.rect(screen, (0, 200, 0), pipe.get_lower_rect(SCREEN_HEIGHT))
        
        score_text = font.render(f"Score: {score}", True, (0, 0, 0))
        screen.blit(score_text, (10, 10))

        if done:
            game_over_text = font.render("Game Over! Press R", True, (255, 0, 0))
            screen.blit(game_over_text, (70, SCREEN_HEIGHT // 2))

        pygame.display.flip()

pygame.quit()