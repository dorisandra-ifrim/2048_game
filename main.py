import pygame
import logic

# Dimmensions
CELL_SIZE = 100
CELL_MARGIN = 15
GRID_SIZE = 4
SCREEN_SIZE = (CELL_SIZE + CELL_MARGIN) * GRID_SIZE + CELL_MARGIN

COLORS = {
    0: (240, 226, 195), 2: (220, 236, 233), 4: (246, 199, 179), 8: (130, 178, 192),
    16: (240, 226, 195), 32: (220, 236, 233), 64: (246, 199, 179), 128: (130, 178, 192),
    256: (240, 226, 195), 512: (220, 236, 233), 1024: (246, 199, 179), 2048: (130, 178, 192)
}

screen = None
FONT = None

def draw_grid(mat):
    screen.fill((149, 102, 76))
    for r in range(GRID_SIZE):
        for c in range(GRID_SIZE):
            val = mat[r][c]
            x = c * (CELL_SIZE + CELL_MARGIN) + CELL_MARGIN
            y = r * (CELL_SIZE + CELL_MARGIN) + CELL_MARGIN

            color = COLORS.get(val, (60, 58, 61))
            pygame.draw.rect(screen, color, (x, y, CELL_SIZE, CELL_SIZE), border_radius = 8)

            if val != 0:
                text = FONT.render(str(val), True, (60, 58, 61))
                text_rect = text.get_rect(center=(x + CELL_SIZE // 2, y + CELL_SIZE // 2))
                screen.blit(text, text_rect)

def main():
    global screen, FONT

    pygame.init()
    pygame.font.init() 

    screen = pygame.display.set_mode((SCREEN_SIZE, SCREEN_SIZE))
    pygame.display.set_caption("2048")
    FONT = pygame.font.SysFont("Consolas", 45, bold=True)
    FONT2 = pygame.font.SysFont("Ubuntu Mono", 60, bold=True)

    mat = logic.add_new_tile(logic.add_new_tile(logic.start_game()))
    won = False
    game_over = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            
            if event.type == pygame.KEYDOWN and not won:
                old_mat = [row[:] for row in mat]
                if event.key == pygame.K_LEFT: mat = logic.move_left(mat)
                elif event.key == pygame.K_RIGHT: mat = logic.move_right(mat)
                elif event.key == pygame.K_UP: mat = logic.move_up(mat)
                elif event.key == pygame.K_DOWN: mat = logic.move_down(mat)

                if old_mat != mat:
                    mat = logic.add_new_tile(mat)
                    if logic.check_win(mat): won = True
                    elif logic.check_game_over(mat): game_over = True

        draw_grid(mat)

        if won:
            win_text = FONT2.render("You won!", True, (60, 58, 61))
            screen.blit(win_text, (50, SCREEN_SIZE // 2))
        
        if game_over:
            lose_text = FONT2.render("Game over!", True, (60, 58, 61))
            screen.blit(lose_text, (50, SCREEN_SIZE // 2 - 50))
            
        pygame.display.flip()

if __name__ == "__main__":
    main()