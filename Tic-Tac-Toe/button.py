#!usr/bin/env python3

#Button class for Tic-Tac-Toe game
#Handles button rendering and click detection

import pygame
from constants import BUTTON_FONT, SMALL_BUTTON_FONT, GRAY, BLACK


class Button:
    #A clickable button class for the game interface
    
    def __init__(self, x, y, width, height, bg_color=GRAY, text="", text_color=BLACK):
        #Initialize a button.
        
        #Args:
        #    x: X position of the button
        #    y: Y position of the button
        #    width: Width of the button
        #    height: Height of the button
        #    bg_color: Background color of the button
        #    text: Text displayed on the button
        #    text_color: Color of the text
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.bg_color = bg_color
        self.text = text
        self.text_color = text_color

    def draw(self, screen):
        #Draw the button on the screen
        pygame.draw.rect(screen, self.bg_color, (self.x, self.y, self.width, self.height))
        
        if self.text != "":
            # Choose appropriate font based on button size
            if self.width >= 300:
                font = BUTTON_FONT
            else:
                font = SMALL_BUTTON_FONT
            
            text_surface = font.render(self.text, True, self.text_color)
            text_rect = text_surface.get_rect(center=(self.x + self.width // 2, self.y + self.height // 2))
            
            # Ensure text fits within button
            if text_rect.width > self.width - 20:
                scaled_font = pygame.font.SysFont("comicsansms", max(12, font.get_height() - 4))
                text_surface = scaled_font.render(self.text, True, self.text_color)
                text_rect = text_surface.get_rect(center=(self.x + self.width // 2, self.y + self.height // 2))
            
            screen.blit(text_surface, text_rect)

    def is_clicked(self, pos):
        #Check if the button was clicked at the given position
        return (self.x <= pos[0] <= self.x + self.width) and (self.y <= pos[1] <= self.y + self.height)
