import pygame

#Initializing pygame library:
pygame.init()

width = 700
height = 500

screen = pygame.display.set_mode((width,height))

# Class is combination of ropeties and functions of an object

# Create a rectangle class
class Rectangle():
    # Every class has a constructor function, that gets intialized automatcally, like a function you never call but gets called automatically.
    def __init__(self):
        self.width = 200
        self.height = 400
        self.color = "pink"
        self.x = 30
        self.y = 30
        self.surface = screen
    
    def display(self):
        self.draw_rect = pygame.draw.rect(self.surface, self.color, (self.x, self.y, self.width, self.height))

    


# CReating Objects
blue_rect =  Rectangle()
# Changing properties of an object
blue_rect.color = "blue"


pink_rect = Rectangle()
while True:
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN:
            screen.fill((255, 255, 255))
            pink_rect.display()
            pygame.display.update()
        elif event.type == pygame.MOUSEBUTTONUP:
            screen.fill((0,0,0))
            blue_rect.display()
            pygame.display.update()












