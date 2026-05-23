import sys
import random
import pygame

# --- Constants ---
VERSION = "1.0.0"
CELL_SIZE = 30
GRID_COLS = 20
GRID_ROWS = 20
WINDOW_WIDTH = CELL_SIZE * GRID_COLS
WINDOW_HEIGHT = CELL_SIZE * GRID_ROWS
FPS = 12

COLOR_BG = (20, 20, 20)
COLOR_GRID = (40, 40, 40)
COLOR_SNAKE = (0, 200, 80)
COLOR_SNAKE_HEAD = (0, 255, 100)
COLOR_FOOD = (255, 60, 60)
COLOR_TEXT = (220, 220, 220)

DIRECTIONS = {
    pygame.K_UP: (0, -1),
    pygame.K_DOWN: (0, 1),
    pygame.K_LEFT: (-1, 0),
    pygame.K_RIGHT: (1, 0),
    pygame.K_w: (0, -1),
    pygame.K_s: (0, 1),
    pygame.K_a: (-1, 0),
    pygame.K_d: (1, 0),
}


class Snake:
    def __init__(self):
        cx, cy = GRID_COLS // 2, GRID_ROWS // 2
        self.body = [(cx, cy), (cx - 1, cy), (cx - 2, cy)]
        self.direction = (1, 0)
        self.growing = False

    def head(self):
        return self.body[0]

    def move(self):
        hx, hy = self.head()
        dx, dy = self.direction
        new_head = (hx + dx, hy + dy)
        self.body.insert(0, new_head)
        if self.growing:
            self.growing = False
        else:
            self.body.pop()

    def set_direction(self, dx, dy):
        if (dx, dy) == (-self.direction[0], -self.direction[1]):
            return
        self.direction = (dx, dy)

    def collides_with_self(self):
        return self.head() in self.body[1:]

    def collides_with_wall(self):
        hx, hy = self.head()
        return hx < 0 or hx >= GRID_COLS or hy < 0 or hy >= GRID_ROWS

    def occupies(self, pos):
        return pos in self.body


class Food:
    def __init__(self):
        self.position = (0, 0)
        self.spawn([])

    def spawn(self, snake_body):
        free = [
            (x, y)
            for x in range(GRID_COLS)
            for y in range(GRID_ROWS)
            if (x, y) not in snake_body
        ]
        self.position = random.choice(free)


class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption(f"Snake v{VERSION}")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("consolas", 24)
        self.font_big = pygame.font.SysFont("consolas", 36)
        self.reset()

    def reset(self):
        self.snake = Snake()
        self.food = Food()
        self.food.spawn(self.snake.body)
        self.score = 0
        self.game_over = False

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if self.game_over:
                    if event.key == pygame.K_r:
                        self.reset()
                    elif event.key == pygame.K_q:
                        return False
                else:
                    if event.key in DIRECTIONS:
                        self.snake.set_direction(*DIRECTIONS[event.key])
        return True

    def update(self):
        if self.game_over:
            return
        self.snake.move()

        if self.snake.collides_with_wall() or self.snake.collides_with_self():
            self.game_over = True
            return

        if self.snake.head() == self.food.position:
            self.snake.growing = True
            self.score += 10
            self.food.spawn(self.snake.body)

    def draw_grid(self):
        for x in range(0, WINDOW_WIDTH, CELL_SIZE):
            pygame.draw.line(self.screen, COLOR_GRID, (x, 0), (x, WINDOW_HEIGHT))
        for y in range(0, WINDOW_HEIGHT, CELL_SIZE):
            pygame.draw.line(self.screen, COLOR_GRID, (0, y), (WINDOW_WIDTH, y))

    def draw(self):
        self.screen.fill(COLOR_BG)
        self.draw_grid()

        for i, (bx, by) in enumerate(self.snake.body):
            rect = pygame.Rect(bx * CELL_SIZE + 1, by * CELL_SIZE + 1, CELL_SIZE - 2, CELL_SIZE - 2)
            color = COLOR_SNAKE_HEAD if i == 0 else COLOR_SNAKE
            pygame.draw.rect(self.screen, color, rect, border_radius=6)

        fx, fy = self.food.position
        food_rect = pygame.Rect(fx * CELL_SIZE + 4, fy * CELL_SIZE + 4, CELL_SIZE - 8, CELL_SIZE - 8)
        pygame.draw.rect(self.screen, COLOR_FOOD, food_rect, border_radius=8)

        score_surf = self.font.render(f"Score: {self.score}", True, COLOR_TEXT)
        self.screen.blit(score_surf, (10, 10))

        if self.game_over:
            overlay = pygame.Surface((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 160))
            self.screen.blit(overlay, (0, 0))

            go_surf = self.font_big.render("GAME OVER", True, (255, 80, 80))
            score_surf = self.font.render(f"Score: {self.score}", True, COLOR_TEXT)
            hint_surf = self.font.render("R - Restart   Q - Quit", True, COLOR_TEXT)

            self.screen.blit(
                go_surf,
                (WINDOW_WIDTH // 2 - go_surf.get_width() // 2, WINDOW_HEIGHT // 2 - 50),
            )
            self.screen.blit(
                score_surf,
                (WINDOW_WIDTH // 2 - score_surf.get_width() // 2, WINDOW_HEIGHT // 2),
            )
            self.screen.blit(
                hint_surf,
                (WINDOW_WIDTH // 2 - hint_surf.get_width() // 2, WINDOW_HEIGHT // 2 + 40),
            )

        pygame.display.flip()

    def run(self):
        running = True
        while running:
            running = self.handle_input()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    Game().run()
