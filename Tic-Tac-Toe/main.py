#!/usr/bin/env python3

#Tic-Tac-Toe Game using Pygame
#A simple tic-tac-toe game with single-player and multiplayer modes.

import pygame
import sys
import random
from pygame.locals import *
from constants import *
from button import Button
from mechanics import reset_board, check_win, check_tie, get_computer_move, get_board, set_board_cell

# Set up the display
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic-Tac-Toe")

# Set up button instances
play = Button(200, 200, 200, 100, bg_color=GREEN, text="Play", text_color=WHITE)
quit_button = Button(200, 350, 200, 100, bg_color=RED, text="Quit", text_color=WHITE)
play_again = Button(200, 200, 200, 100, bg_color=GREEN, text="Play Again", text_color=WHITE)
quit_button2 = Button(200, 350, 200, 100, bg_color=RED, text="Quit", text_color=WHITE)
pvp_button = Button(150, 200, 300, 100, bg_color=BLUE, text="Player vs Player", text_color=WHITE)
pvc_button = Button(150, 350, 300, 100, bg_color=BLUE, text="Player vs Computer", text_color=WHITE)
choose_X = Button(150, 200, 300, 100, bg_color=BLUE, text="Choose X", text_color=WHITE)
choose_O = Button(150, 350, 300, 100, bg_color=BLUE, text="Choose O", text_color=WHITE)

# Global game state variables
game_mode = None
player_symbol = None
computer_symbol = None
player1_name = None
player2_name = None
player1_score = 0
player2_score = 0


# Ask for player game mode
def choose_game_mode():
    #Display game mode selection screen
    choosing_mode = True
    while choosing_mode:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == MOUSEBUTTONDOWN:
                if pvp_button.is_clicked(event.pos):
                    return "pvp"
                elif pvc_button.is_clicked(event.pos):
                    return "pvc"
        
        screen.fill(LIGHT_BLUE_BG)
        pygame.draw.rect(screen, BLUE, (20, 20, WIDTH - 40, HEIGHT - 40), 5)
        
        title_surface = MENU_TITLE_FONT.render("Choose Game Mode", True, BLUE)
        title_rect = title_surface.get_rect(center=(WIDTH // 2, 60))
        screen.blit(title_surface, title_rect)
        pygame.draw.line(screen, BLUE, (80, 100), (WIDTH - 80, 100), 3)
        
        mouse_pos = pygame.mouse.get_pos()
        pvp_button.bg_color = BUTTON_HOVER_BLUE if pvp_button.is_clicked(mouse_pos) else BLUE
        pvc_button.bg_color = BUTTON_HOVER_BLUE if pvc_button.is_clicked(mouse_pos) else BLUE
        
        pvp_button.draw(screen)
        pvc_button.draw(screen)
        pygame.display.update()


# Ask for player name
def ask_player_name(player_num):
    #Display player name input screen
    asking_name = True
    name = ""
    while asking_name:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == KEYDOWN:
                if event.key == K_RETURN:
                    return name
                elif event.key == K_BACKSPACE:
                    name = name[:-1]
                else:
                    name += event.unicode
        
        screen.fill(LIGHT_BLUE_BG)
        pygame.draw.rect(screen, BLUE, (20, 20, WIDTH - 40, HEIGHT - 40), 5)
        
        title_surface = MENU_TITLE_FONT.render(f"Player {player_num}", True, BLUE)
        title_rect = title_surface.get_rect(center=(WIDTH // 2, 60))
        screen.blit(title_surface, title_rect)
        pygame.draw.line(screen, BLUE, (80, 100), (WIDTH - 80, 100), 3)
        
        prompt_font = pygame.font.SysFont("comicsansms", 35)
        prompt_surface = prompt_font.render("Enter Your Name:", True, BLACK)
        prompt_rect = prompt_surface.get_rect(center=(WIDTH // 2, 220))
        screen.blit(prompt_surface, prompt_rect)
        
        input_box = pygame.Rect(100, 300, 400, 60)
        pygame.draw.rect(screen, WHITE, input_box)
        pygame.draw.rect(screen, BLUE, input_box, 3)
        
        name_surface = FONT.render(name, True, BLACK)
        name_rect = name_surface.get_rect(center=(input_box.centerx, input_box.centery))
        screen.blit(name_surface, name_rect)
        
        hint_font = pygame.font.SysFont("comicsansms", 18)
        hint_surface = hint_font.render("Press ENTER to confirm", True, (100, 100, 100))
        hint_rect = hint_surface.get_rect(center=(WIDTH // 2, HEIGHT - 60))
        screen.blit(hint_surface, hint_rect)
        
        pygame.display.update()


# Ask for player symbol
def choose_player_symbol():
    #Display player symbol selection screen
    choosing_symbol = True
    while choosing_symbol:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == MOUSEBUTTONDOWN:
                if choose_X.is_clicked(event.pos):
                    return "X"
                elif choose_O.is_clicked(event.pos):
                    return "O"
        
        screen.fill(LIGHT_BLUE_BG)
        pygame.draw.rect(screen, BLUE, (20, 20, WIDTH - 40, HEIGHT - 40), 5)
        
        title_surface = MENU_TITLE_FONT.render("Choose Your Symbol", True, BLUE)
        title_rect = title_surface.get_rect(center=(WIDTH // 2, 60))
        screen.blit(title_surface, title_rect)
        pygame.draw.line(screen, BLUE, (80, 100), (WIDTH - 80, 100), 3)
        
        mouse_pos = pygame.mouse.get_pos()
        choose_X.bg_color = (100, 150, 255) if choose_X.is_clicked(mouse_pos) else BLUE
        choose_O.bg_color = (100, 150, 255) if choose_O.is_clicked(mouse_pos) else BLUE
        
        choose_X.draw(screen)
        choose_O.draw(screen)
        pygame.display.update()


# Decide who goes first
def decide_first_player(player1_name, player2_name):
    #Randomly decide which player goes first
    return player1_name if random.randint(0, 1) == 0 else player2_name


# Draw the board
def draw_board():
    #Draw the game board grid with border
    board = get_board()
    
    # Draw outer border
    border_rect = pygame.Rect(BOARD_MARGIN - 5, BOARD_MARGIN - 5, BOARD_WIDTH + 10, BOARD_HEIGHT + 10)
    pygame.draw.rect(screen, BLUE, border_rect, 5)
    
    # Draw inner background
    inner_rect = pygame.Rect(BOARD_MARGIN, BOARD_MARGIN, BOARD_WIDTH, BOARD_HEIGHT)
    pygame.draw.rect(screen, WHITE, inner_rect)
    
    # Draw grid lines
    for i in range(1, BOARD_SIZE):
        # Horizontal lines
        start_x = BOARD_MARGIN
        end_x = BOARD_MARGIN + BOARD_WIDTH
        y = BOARD_MARGIN + i * CELL_SIZE
        pygame.draw.line(screen, BLACK, (start_x, y), (end_x, y), 2)
        
        # Vertical lines
        start_y = BOARD_MARGIN
        end_y = BOARD_MARGIN + BOARD_HEIGHT
        x = BOARD_MARGIN + i * CELL_SIZE
        pygame.draw.line(screen, BLACK, (x, start_y), (x, end_y), 2)
    
    # Draw X's and O's
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            if board[row][col] == "X":
                text_surface = FONT.render("X", True, RED)
                x = BOARD_MARGIN + col * CELL_SIZE + CELL_SIZE // 2
                y = BOARD_MARGIN + row * CELL_SIZE + CELL_SIZE // 2
                text_rect = text_surface.get_rect(center=(x, y))
                screen.blit(text_surface, text_rect)
            elif board[row][col] == "O":
                text_surface = FONT.render("O", True, BLUE)
                x = BOARD_MARGIN + col * CELL_SIZE + CELL_SIZE // 2
                y = BOARD_MARGIN + row * CELL_SIZE + CELL_SIZE // 2
                text_rect = text_surface.get_rect(center=(x, y))
                screen.blit(text_surface, text_rect)


# Draw the score
def draw_score(player1_name, player2_name, player1_score, player2_score):
    #Draw the score at the bottom of the screen
    text_surface = SCORE_FONT.render(f"{player1_name}: {player1_score}  {player2_name}: {player2_score}", True, BLACK)
    text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT - 30))
    screen.blit(text_surface, text_rect)


# Draw the current turn
def draw_turn(turn):
    #Draw whose turn it is at the top of the screen
    text_surface = SCORE_FONT.render(f"{turn}'s Turn", True, BLACK)
    text_rect = text_surface.get_rect(center=(WIDTH // 2, 30))
    screen.blit(text_surface, text_rect)


# Get player move
def get_player_move(turn):
    #Get the player's move from mouse clicks
    getting_move = True
    while getting_move:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == MOUSEBUTTONDOWN:
                # Account for board offset
                click_x = event.pos[0] - BOARD_MARGIN
                click_y = event.pos[1] - BOARD_MARGIN
                col = click_x // CELL_SIZE
                row = click_y // CELL_SIZE
                board = get_board()
                if 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE and board[row][col] == "":
                    return row, col
        
        screen.fill(WHITE)
        draw_board()
        draw_score(player1_name, player2_name, player1_score, player2_score)
        draw_turn(turn)
        pygame.display.update()


# Display main menu
def display_menu():
    #Display the main menu screen
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == MOUSEBUTTONDOWN:
                if play.is_clicked(event.pos):
                    return
                elif quit_button.is_clicked(event.pos):
                    pygame.quit()
                    sys.exit()
        
        screen.fill(LIGHT_BLUE_BG)
        pygame.draw.rect(screen, BLUE, (20, 20, WIDTH - 40, HEIGHT - 40), 5)
        
        title_font = pygame.font.SysFont("comicsansms", 50)
        shadow_surface = title_font.render("Tic-Tac-Toe", True, SHADOW_BLUE)
        shadow_rect = shadow_surface.get_rect(center=(WIDTH // 2 + 3, 63 + 3))
        screen.blit(shadow_surface, shadow_rect)
        
        title_surface = title_font.render("Tic-Tac-Toe", True, BLUE)
        title_rect = title_surface.get_rect(center=(WIDTH // 2, 63))
        screen.blit(title_surface, title_rect)
        
        pygame.draw.line(screen, BLUE, (80, 100), (WIDTH - 80, 100), 3)
        
        mouse_pos = pygame.mouse.get_pos()
        play.bg_color = BUTTON_HOVER_GREEN if play.is_clicked(mouse_pos) else GREEN
        quit_button.bg_color = BUTTON_HOVER_RED if quit_button.is_clicked(mouse_pos) else RED
        
        play.draw(screen)
        quit_button.draw(screen)
        
        welcome_font = pygame.font.SysFont("comicsansms", 20)
        welcome_text = welcome_font.render("Welcome to Tic-Tac-Toe!", True, BLUE)
        welcome_rect = welcome_text.get_rect(center=(WIDTH // 2, HEIGHT - 80))
        screen.blit(welcome_text, welcome_rect)
        
        pygame.display.update()


# Display game over screen
def display_game_over(winner):
    #Display the game over screen
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == MOUSEBUTTONDOWN:
                if play_again.is_clicked(event.pos):
                    reset_board()
                    return
                elif quit_button2.is_clicked(event.pos):
                    pygame.quit()
                    sys.exit()
        
        screen.fill(LIGHT_BLUE_BG)
        pygame.draw.rect(screen, BLUE, (20, 20, WIDTH - 40, HEIGHT - 40), 5)
        
        if winner == "tie":
            text = "It's a tie!"
            color = BLUE
        else:
            text = f"{winner} wins!"
            color = GREEN
        
        title_font = pygame.font.SysFont("comicsansms", 45)
        rendered = title_font.render(text, True, color)
        text_rect = rendered.get_rect(center=(WIDTH // 2, 70))
        screen.blit(rendered, text_rect)
        pygame.draw.line(screen, BLUE, (80, 110), (WIDTH - 80, 110), 3)
        
        mouse_pos = pygame.mouse.get_pos()
        play_again.bg_color = BUTTON_HOVER_GREEN if play_again.is_clicked(mouse_pos) else GREEN
        quit_button2.bg_color = BUTTON_HOVER_RED if quit_button2.is_clicked(mouse_pos) else RED
        
        play_again.draw(screen)
        quit_button2.draw(screen)
        pygame.display.update()


# Main game loop
def main():
    #Main game loop
    global game_mode, player_symbol, computer_symbol, player1_name, player2_name, player1_score, player2_score
    
    display_menu()
    game_mode = choose_game_mode()
    player1_name = ask_player_name(1)
    
    if game_mode == "pvp":
        player2_name = ask_player_name(2)
    else:
        player2_name = COMPUTER_NAME
    
    player_symbol = choose_player_symbol()
    computer_symbol = "O" if player_symbol == "X" else "X"
    turn = decide_first_player(player1_name, player2_name)
    player1_score = 0
    player2_score = 0

    while True:
        screen.fill(WHITE)
        draw_board()
        draw_score(player1_name, player2_name, player1_score, player2_score)
        draw_turn(turn)
        pygame.display.update()

        if turn == player1_name:
            row, col = get_player_move(turn)
            set_board_cell(row, col, player_symbol)
            
            if check_win(player_symbol):
                player1_score += 1
                display_game_over(player1_name)
                continue
            elif check_tie():
                display_game_over("tie")
                continue
            turn = player2_name
        else:
            if game_mode == "pvc":
                row, col = get_computer_move(player_symbol, computer_symbol)
                set_board_cell(row, col, computer_symbol)
                
                if check_win(computer_symbol):
                    player2_score += 1
                    display_game_over(player2_name)
                    continue
                elif check_tie():
                    display_game_over("tie")
                    continue
                turn = player1_name
            else:
                row, col = get_player_move(turn)
                set_board_cell(row, col, computer_symbol)
                
                if check_win(computer_symbol):
                    player2_score += 1
                    display_game_over(player2_name)
                    continue
                elif check_tie():
                    display_game_over("tie")
                    continue
                turn = player1_name


if __name__ == "__main__":
    main()