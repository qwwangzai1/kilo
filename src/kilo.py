from settings import *

pygame.init()

print((COLS*CHAR_WIDTH, ROWS*CHAR_HEIGHT))
screen = pygame.display.set_mode((COLS*CHAR_WIDTH, ROWS*CHAR_HEIGHT))
clock = pygame.time.Clock()


cursor = pygame.Surface((1, CHAR_HEIGHT))
cursor.fill("white")


def move_cursor(key):
    global cx,cy
    if key == pygame.K_LEFT:
        cx -= 1
    elif key == pygame.K_RIGHT:
        cx += 1
    elif key == pygame.K_UP:
        cy -= 1
    elif key == pygame.K_DOWN:
        cy += 1

mapping = {
    pygame.K_LEFT: move_cursor,
    pygame.K_RIGHT: move_cursor,
    pygame.K_DOWN: move_cursor,
    pygame.K_UP: move_cursor
}

def handle_ctrl_key_press(key):
    print("Ctrl -", chr(key))

def handle_key_press(key):
    if key in mapping:
        mapping[key](key)
    else:
        print(key)

def refresh():
    screen.fill("black")



while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()

        elif event.type == pygame.KEYDOWN:
            if event.mod & pygame.KMOD_CTRL:
                if event.key < 130:
                    print(event.key)
                    handle_ctrl_key_press(event.key)
            else:
                handle_key_press(event.key)

            
    screen.fill("black")
    screen.blit(img, (0, 0))
 
    pressed_code = [i for i, key in enumerate(pygame.key.get_pressed()) if key]
    # print(pressed_code)

    print( pressed_code, pygame.K_UP)
    
    if pygame.time.get_ticks() % 800 > 400:
        pass
    else:
        cursor_surf = pygame.Surface((COLS*CHAR_WIDTH, ROWS*CHAR_HEIGHT), pygame.SRCALPHA)
        cursor.fill("white")
        cursor_surf.blit(cursor, (cx*CHAR_WIDTH, cy*CHAR_HEIGHT))
        screen.blit(cursor_surf, (0,0))

    pygame.display.flip()
    clock.tick(60)