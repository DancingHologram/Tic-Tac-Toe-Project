#!usr/bin/env python3

#Constants file for Tic-Tac-Toe game
#Contains all game constants, colors, fonts, and display settings

import pygame

# Initialize pygame first
pygame.init()

# Display settings
WIDTH = 600
HEIGHT = 600

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
GRAY = (128, 128, 128)
LIGHT_BLUE_BG = (240, 248, 255)
SHADOW_BLUE = (100, 100, 200)
BUTTON_HOVER_BLUE = (0, 150, 255)
BUTTON_HOVER_GREEN = (0, 200, 0)
BUTTON_HOVER_RED = (200, 0, 0)

# Fonts
FONT = pygame.font.SysFont("comicsansms", 40)
MENU_FONT = pygame.font.SysFont("comicsansms", 60)
SCORE_FONT = pygame.font.SysFont("comicsansms", 30)
WINNER_FONT = pygame.font.SysFont("comicsansms", 50)
BUTTON_FONT = pygame.font.SysFont("comicsansms", 24)
SMALL_BUTTON_FONT = pygame.font.SysFont("comicsansms", 20)
TITLE_FONT = pygame.font.SysFont("comicsansms", 50)
MENU_TITLE_FONT = pygame.font.SysFont("comicsansms", 40)

# Game variables
BOARD_SIZE = 3
BOARD_WIDTH = 450  # Game board width (smaller than screen)
BOARD_HEIGHT = 450  # Game board height (smaller than screen)
BOARD_MARGIN = (WIDTH - BOARD_WIDTH) // 2  # Center the board (75 pixels on each side)
CELL_SIZE = BOARD_WIDTH // BOARD_SIZE  # 150 pixels per cell
POINTS_TO_WIN = 3
FPS = 60
COMPUTER_NAME = "Computer"
