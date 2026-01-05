import pygame
import sys
import os

# initializer
pygame.init()

# setup variables
WIDTH, HEIGHT = 800, 608
PLAYER_BASE_SPEED = 4
PLAYER_SPRINT_SPEED = 8
TILE = 32
FEET_W, FEET_H = 24, 6 # 20, 8

# creates screen and sets caption
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Escape the Maze")

# sets time
clock = pygame.time.Clock()

# stores file path and level file
MAP_DIR = "/Users/leocabida/Desktop/PythonProject3"
MAP_FILE = "levels/level5.txt"
SHOW_GOAL = True

def scale(img, factor):
    width, height = img.get_size()
    return pygame.transform.scale(img, (int(width * factor), int(height * factor)))

# dictionary that holds player images and wall and goal variables
IMAGE_DIR = os.path.join(os.path.dirname(__file__), "images")
PLAYER_IMAGES = {
    "down": scale(pygame.image.load(os.path.join(IMAGE_DIR, "Face Down.png")), 0.75),
    "left": scale(pygame.image.load(os.path.join(IMAGE_DIR, "Face Left.png")), 0.75),
    "right": scale(pygame.image.load(os.path.join(IMAGE_DIR, "Face Right.png")), 0.75),
    "up": scale(pygame.image.load(os.path.join(IMAGE_DIR, "Face Up.png")), 0.75),
}
IMAGE_WALL = pygame.image.load(os.path.join(IMAGE_DIR, "Wall.png"))
IMAGE_GOAL = pygame.image.load(os.path.join(IMAGE_DIR, "goal.png"))

# reads level file and loads map
def load_map(filename):
    path = os.path.join(MAP_DIR, filename)
    with open(path, "r") as f:
        return [line.strip() for line in f.readlines()]

class Player:
    # initializer method that sets up the player
    def __init__(self, pos):
        self.image = PLAYER_IMAGES["down"]
        self.direction = "down"
        self.rect = self.image.get_rect(topleft = pos)
        self.feet = pygame.Rect(0, 0, FEET_W, FEET_H)
        self. feet.centerx = self.rect.centerx
        self.feet.bottom = self.rect.bottom
        self.speed = PLAYER_BASE_SPEED

    # handles horizontal and vertical movement
    def move(self, dx, dy, walls):
        # horizontal movement
        self.rect.x += dx

        self.feet.centerx = self.rect.centerx
        self.feet.bottom = self.rect.bottom

        for w in walls:
            if self.feet.colliderect(w):
                if dx > 0:
                    self.rect.right = w.left
                elif dx < 0:
                    self.rect.left = w.right

        # vertical movement
        self.rect.y += dy

        self.feet.centerx = self.rect.centerx
        self.feet.bottom = self.rect.bottom

        for w in walls:
            if self.feet.colliderect(w):
                if dy > 0:
                    self.rect.bottom = w.top
                elif dy < 0:
                    self.rect.top = w.bottom

                    self.feet.centerx = self.rect.centerx
                    self.feet.bottom = self.rect.bottom

        # keeps player inside of screen
        self.rect.clamp_ip(screen.get_rect())
        self.feet.centerx = self.rect.centerx
        self.feet.bottom = self.rect.bottom

    # handles player direction
    def change_direction(self, dx, dy):
        if dx > 0:
            self.direction = "right"
        elif dx < 0:
            self.direction = "left"
        elif dy > 0:
            self.direction = "down"
        elif dy < 0:
            self.direction = "up"
        self.image = PLAYER_IMAGES[self.direction]

    # draws from the top left of the screen
    def draw(self, surface):
        surface.blit(self.image, self.rect.topleft)

# builds walls from map
def build(level_map):
    walls = []
    wall_positions = []
    for r, row in enumerate(level_map):
        for c, char in enumerate(row):
            if char == "#":
                x = c * TILE
                y = r * TILE
                wall_rect = pygame.Rect(x, y, TILE, TILE)
                walls.append(wall_rect)
                wall_positions.append((x,y))
    return walls, wall_positions

# sets up how the character moves and helps build the game
def main():
    # initializes the level and sets up where wall and goal placement is
    level = load_map(MAP_FILE)
    walls, wall_positions = build(level)
    goal =  pygame.Rect(WIDTH - (2 * TILE), HEIGHT - (2 * TILE), TILE, TILE)

    player = Player((TILE + 5, TILE + 5))

    running = True
    # Allows for character movement and level management while game is running
    while running:

        dt = clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        # Handles the speed at which the character is moving
        keys = pygame.key.get_pressed()
        sprinting = keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]
        speed = PLAYER_SPRINT_SPEED if sprinting else PLAYER_BASE_SPEED

        # Manages speed depending on which arrow key is pressed
        dx = dy = 0
        if keys[pygame.K_LEFT]:
            dx = -speed
        elif keys[pygame.K_RIGHT]:
            dx = speed

        if keys[pygame.K_UP]:
            dy = -speed
        elif keys[pygame.K_DOWN]:
            dy = speed

        player.move(dx, dy, walls)
        player.change_direction(dx, dy)

        screen.fill((30, 30, 40))

        # Goes through the wall positions and places a wall image at said positions
        for (x, y) in wall_positions:
            screen.blit(IMAGE_WALL, (x, y))

        if SHOW_GOAL:
            screen.blit(IMAGE_GOAL, goal.topleft)

        player.draw(screen)

        # Displays text for when the player wins/touches the goal
        if SHOW_GOAL and player.rect.colliderect(goal):
            font = pygame.font.SysFont(None, 60)
            text = font.render("YOU WIN", True, (255,255, 0))
            text_rect = text.get_rect(center = (WIDTH//2, 50))
            screen.blit(text, text_rect)

        pygame.display.flip()

    # Allows you to exit the game when it's finished
    pygame.quit()
    sys.exit()

# Calls the main function
if __name__ == "__main__":
    main()