import pygame  # Import pygame library for game functions
import random  # Import random for generating random numbers
import sys     # Import sys to allow clean exit
# Initialize Pygame
pygame.init()  # Initializes all pygame modules
# Screen setup
SCREEN_WIDTH = 650  # Width of the game window
SCREEN_HEIGHT = 650  # Height of the game window
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))  # Create game window
pygame.display.set_caption("LIZARD JUMP: FINAL PLAYABLE EDITION")  # Set window title
clock = pygame.time.Clock()  # Clock object to control frame rate
# Colors
WHITE = (255, 255, 255)  # White color
BLACK = (0, 0, 0)  # Black color
SKY_BLUE = (135, 206, 235)  # Background sky color
GREEN = (0, 255, 0)  # Platform color
RED = (255, 0, 0)  # RocketTrap color
ORANGE = (255, 165, 0)  # JumpPad color
GOLD = (255, 215, 0)  # Coin outer color
PURPLE = (125, 0, 125)  # Not used, kept for future
DARK_BLUE = (100, 126, 225)  # Not used, kept for future
# Parallax background layers
bg_layer1 = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))  # Base background surface
bg_layer1.fill(SKY_BLUE)  # Fill with sky blue color
bg_layer2 = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)  # Transparent layer
for i in range(0, SCREEN_WIDTH, 20):  # Loop to add small circles for parallax effect
    pygame.draw.circle(bg_layer2, (200, 200, 255, 50), (i, SCREEN_HEIGHT // 2), 5)  # Draw semi-transparent circles
# Player class
class Player:
    def __init__(self):  # Constructor
        self.reset()  # Initialize player variables
    def reset(self):  # Reset player position and state
        self.x = 200  # Starting X position
        self.y = 500  # Starting Y position
        self.width = 30  # Player width for collision
        self.height = 50  # Player height for collision
        self.speed_y = 0  # Vertical speed starts at 0
        self.jumping = False  # Player not jumping initially
    def draw(self):  # Draw the player on screen
        pygame.draw.circle(screen, (255, 200, 150), (self.x, self.y - 15), 10)  # Draw head
        pygame.draw.rect(screen, (0, 0, 200), (self.x - 10, self.y, 20, 30))  # Draw body
        pygame.draw.line(screen, (0, 0, 200), (self.x - 10, self.y + 10), (self.x - 20, self.y + 5), 3)  # Left arm
        pygame.draw.line(screen, (0, 0, 200), (self.x + 10, self.y + 10), (self.x + 20, self.y + 5), 3)  # Right arm
        pygame.draw.line(screen, (100, 0, 100), (self.x - 5, self.y + 30), (self.x - 10, self.y + 45), 3)  # Left leg
        pygame.draw.line(screen, (100, 0, 100), (self.x + 5, self.y + 30), (self.x + 10, self.y + 45), 3)  # Right leg
        pygame.draw.circle(screen, BLACK, (self.x - 4, self.y - 17), 2)  # Left eye
        pygame.draw.circle(screen, BLACK, (self.x + 4, self.y - 17), 2)  # Right eye
    def move(self, platforms, spikes, coins):  # Handle player movement and collisions
        keys = pygame.key.get_pressed()  # Get pressed keys
        if keys[pygame.K_LEFT]:  # Move left
            self.x -= 5
        if keys[pygame.K_RIGHT]:  # Move right
            self.x += 5
        # Screen wrap
        if self.x > SCREEN_WIDTH:  # If player goes beyond right
            self.x = 0
        if self.x < 0:  # If player goes beyond left
            self.x = SCREEN_WIDTH
        # Gravity
        self.speed_y += 0.5  # Apply gravity
        self.y += self.speed_y  # Update vertical position
        landed = False  # Track if player landed on platform
        for platform in platforms:  # Check collision with each platform
            if (self.speed_y > 0 and
                self.y + self.height >= platform.y and
                self.y + self.height <= platform.y + 15 and
                self.x + self.width // 2 > platform.x and
                self.x - self.width // 2 < platform.x + platform.width):
                if isinstance(platform, JumpPad):  # JumpPad boosts higher
                    self.speed_y = -18
                elif isinstance(platform, RocketTrap):  # RocketTrap kills player
                    return "dead"
                else:  # Normal platform jump
                    self.speed_y = -12
                self.y = platform.y - self.height  # Align player on top of platform
                landed = True
                break  # Stop checking further platforms
        if not landed:  # Check spikes only if not landed
            for spike in spikes:
                if (self.y + self.height > spike.y and
                    self.x + self.width // 2 > spike.x and
                    self.x - self.width // 2 < spike.x + spike.width and
                    self.y + self.height < spike.y + spike.height + 10):
                    return "dead"
        # Check coin collection
        for coin in coins[:]:  # Iterate over a copy
            if (self.x - 15 < coin.x < self.x + 15 and
                self.y - 15 < coin.y < self.y + 30):
                coins.remove(coin)  # Remove collected coin
                return "coin"
        if self.y > SCREEN_HEIGHT + 50:  # If player falls below screen
            return "dead"
        return "alive"  # No death or coin collected
# Platform class
class Platform:
    def __init__(self, y, is_safe=False):
        self.width = random.choice([120, 140, 160])  # Random platform width
        self.height = 10  # Fixed platform height
        self.x = random.randint(0, SCREEN_WIDTH - self.width)  # Random horizontal position
        self.y = y  # Vertical position
        self.color = GREEN  # Default color
        self.is_safe = is_safe  # Flag for starting safe platforms
    def draw(self):  # Draw platform
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height), border_radius=5)
# JumpPad platform
class JumpPad(Platform):
    def __init__(self, y):
        super().__init__(y)  # Inherit Platform
        self.color = ORANGE  # Orange color
        self.width = 100  # Fixed width
# RocketTrap platform
class RocketTrap(Platform):
    def __init__(self, y):
        super().__init__(y)
        self.color = RED  # Red color for deadly trap
# Spike class
class Spike:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 20
        self.height = 15
    def draw(self):
        pygame.draw.polygon(screen, BLACK, [
            (self.x, self.y + self.height),
            (self.x + self.width // 2, self.y),
            (self.x + self.width, self.y + self.height)
        ])
# Coin class
class Coin:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 8
        self.collected = False
    def draw(self):
        if not self.collected:
            pygame.draw.circle(screen, GOLD, (self.x, self.y), self.radius)
            pygame.draw.circle(screen, ORANGE, (self.x, self.y), self.radius - 3)
# Reset game function
def reset_game():
    global player, platforms, spikes, coins, score, coins_collected, scroll_y
    player = Player()  # Create player instance
    platforms = []  # Reset platform list
    spikes = []  # Reset spike list
    coins = []  # Reset coin list
    score = 0  # Reset score
    coins_collected = 0  # Reset coin counter
    scroll_y = 0  # Reset scroll value 
    start_y = 550  # Starting Y for first platform
    starting_platform = Platform(start_y, is_safe=True)  # Create first safe platform
    starting_platform.x = player.x - starting_platform.width // 2  # Align with player X
    platforms.append(starting_platform)  # Add to platform list
    # Create first few safe platforms with coins
    for i in range(5):
        platform_y = start_y - (i + 1) * 45  # Vertical spacing
        p = Platform(platform_y, is_safe=True)
        platforms.append(p)
        if random.random() < 0.8:  # 80% chance to spawn coin
            coins.append(Coin(p.x + p.width // 2, p.y - 30))
    # Create remaining platforms with randomness
    current_y = platforms[-1].y - 50
    last_x = platforms[-1].x
    for _ in range(20):
        platform_y = current_y - random.randint(30, 45)
        max_shift = 50
        new_x = last_x + random.randint(-max_shift, max_shift)
        new_x = max(0, min(new_x, SCREEN_WIDTH - 140))
        rand = random.random()
        if rand < 0.1:
            p = JumpPad(platform_y)
        elif rand < 0.15:
            p = RocketTrap(platform_y)
        else:
            p = Platform(platform_y)
            p.x = new_x
            if not p.is_safe and random.random() < 0.3 and p.width > 100:
                spikes.append(Spike(p.x + p.width // 2 - 10, p.y - 15))
            if random.random() < 0.6:
                coins.append(Coin(p.x + p.width // 2, p.y - 30))
        platforms.append(p)
        current_y = platform_y
        last_x = p.x
reset_game()  # Initialize game state
font = pygame.font.SysFont("Arial", 24)  # Font for text display
game_over = False  # Game over flag
running = True  # Main loop flag
# Main game loop
while running:
    screen.blit(bg_layer1, (0, 0))  # Draw base background
    screen.blit(bg_layer2, (0, scroll_y % SCREEN_HEIGHT))  # Draw parallax layer
    screen.blit(bg_layer2, (0, (scroll_y % SCREEN_HEIGHT) - SCREEN_HEIGHT))  # Wrap parallax
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:  # Quit window
            running = False
        if event.type == pygame.KEYDOWN and game_over:
            if event.key == pygame.K_r:  # Reset on R
                reset_game()
                game_over = False
    if not game_over:
        result = player.move(platforms, spikes, coins)  # Move player and check collisions
        if result == "dead":  # Player died
            game_over = True
        elif result == "coin":  # Player collected coin
            coins_collected += 1
            score += 10
        # Screen scrolling when player goes up
        if player.y < SCREEN_HEIGHT // 2:
            scroll = SCREEN_HEIGHT // 2 - player.y
            player.y = SCREEN_HEIGHT // 2
            scroll_y += scroll
            # Move platforms, remove old, add new
            for platform in platforms[:]:
                platform.y += scroll
                if platform.y > SCREEN_HEIGHT:
                    platforms.remove(platform)
                    new_y = min(p.y for p in platforms) - random.randint(30, 45)
                    last_x = max(p.x for p in platforms)
                    max_shift = 50
                    new_x = last_x + random.randint(-max_shift, max_shift)
                    new_x = max(0, min(new_x, SCREEN_WIDTH - 140))
                    rand = random.random()
                    if rand < 0.1:
                        new_platform = JumpPad(new_y)
                    elif rand < 0.15:
                        new_platform = RocketTrap(new_y)
                    else:
                        new_platform = Platform(new_y)
                        new_platform.x = new_x
                        if not new_platform.is_safe and random.random() < 0.3 and new_platform.width > 100:
                            spikes.append(Spike(new_platform.x + new_platform.width // 2 - 10, new_platform.y - 15))
                        if random.random() < 0.6:
                            coins.append(Coin(new_platform.x + new_platform.width // 2, new_platform.y - 30))
                    platforms.append(new_platform)
            # Move spikes with scroll
            for spike in spikes[:]:
                spike.y += scroll
                if spike.y > SCREEN_HEIGHT:
                    spikes.remove(spike)
            # Move coins with scroll
            for coin in coins[:]:
                coin.y += scroll
                if coin.y > SCREEN_HEIGHT:
                    coins.remove(coin)
            score += abs(scroll) // 10  # Increment score based on scroll
    # Draw everything
    player.draw()  # Draw player
    for platform in platforms:  # Draw platforms
        platform.draw()
    for spike in spikes:  # Draw spikes
        spike.draw()
    for coin in coins:  # Draw coins
        coin.draw()
    # Draw score and coin counter
    score_text = font.render(f"Score: {score}", True, BLACK)
    coins_text = font.render(f"Coins: {coins_collected}", True, BLACK)
    screen.blit(score_text, (10, 10))
    screen.blit(coins_text, (10, 40))
    # Game over text
    if game_over:
        game_over_text = font.render("GAME OVER! Press R to restart", True, RED)
        screen.blit(game_over_text, (SCREEN_WIDTH // 2 - 150, SCREEN_HEIGHT // 2))
    pygame.display.update()  # Refresh screen
    clock.tick(60)  # Maintain 60 FPS
Py.Ruseme() # Resume 
pygame.quit()  # Quit pygame
sys.exit()  # Exit program
