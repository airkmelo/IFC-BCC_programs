import pygame
import math

# Configurações básicas
WIDTH, HEIGHT = 800, 600
FOV = math.pi / 3
HALF_FOV = FOV / 2
NUM_RAYS = 120
MAX_DEPTH = 800
SCALE = WIDTH // NUM_RAYS

# Cores
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
RED = (255, 0, 0)

# Mapa
MAP = [
    "########",
    "#      #",
    "#  ##  #",
    "#      #",
    "########"
]
MAP_WIDTH, MAP_HEIGHT = len(MAP[0]), len(MAP)
TILE_SIZE = WIDTH // MAP_WIDTH

# Jogador
player_x, player_y = 200, 200
player_angle = 0
player_speed = 2

# Inicializa o pygame
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()

def cast_rays():
    start_angle = player_angle - HALF_FOV
    for ray in range(NUM_RAYS):
        angle = start_angle + ray * (FOV / NUM_RAYS)
        sin_a = math.sin(angle)
        cos_a = math.cos(angle)
        
        for depth in range(MAX_DEPTH):
            target_x = int(player_x + cos_a * depth)
            target_y = int(player_y + sin_a * depth)
            
            if MAP[target_y // TILE_SIZE][target_x // TILE_SIZE] == "#":
                depth *= math.cos(player_angle - angle)  # Correção de efeito peixe
                wall_height = min(HEIGHT, 5000 / (depth + 0.0001))
                pygame.draw.rect(screen, WHITE, (ray * SCALE, HEIGHT//2 - wall_height//2, SCALE, wall_height))
                break

def move_player():
    global player_x, player_y, player_angle
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        player_angle -= 0.05
    if keys[pygame.K_RIGHT]:
        player_angle += 0.05
    if keys[pygame.K_UP]:
        player_x += math.cos(player_angle) * player_speed
        player_y += math.sin(player_angle) * player_speed
    if keys[pygame.K_DOWN]:
        player_x -= math.cos(player_angle) * player_speed
        player_y -= math.sin(player_angle) * player_speed

running = True
while running:
    screen.fill(BLACK)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    move_player()
    cast_rays()
    
    pygame.display.flip()
    clock.tick(60)

pygame.quit()