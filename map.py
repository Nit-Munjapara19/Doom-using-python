import pygame as pg

_ = False
mini_map = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, _, _, _, _, _, _, _, _, _, _, _, 1],
    [1, _, _, _, 1, 1, _, 1, 1, 1, _, _, 1],
    [1, _, _, _, _, 1, _, _, _, 1, _, _, 1],
    [1, _, _, 1, _, 1, 1, 1, _, 1, _, _, 1],
    [1, _, _, _, _, _, _, _, _, _, _, _, 1],
    [1, _, _, 1, 1, _, _, 1, 1, 1, _, _, 1],
    [1, _, _, _, _, _, _, _, _, _, _, _, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]

class Map:
    def __init__(self,game):
        self.game = game
        self.mini_map = mini_map
        self.world_map = {}
        self.get_map()

    def get_map(self):
        for j,row in enumerate(self.mini_map):  # enumerate() is used when we want both the item and its index number while looping
            for i,value in enumerate(row):
                if value:
                    self.world_map[(i,j)] = value

    def draw(self):
        [pg.draw.rect(self.game.screen,'darkgray',(pos[0]*65,pos[1]*65,65,65),2)  for pos in self.world_map]
        # (pos[0]*65,pos[1]*65,65,65) = (x, y, width, height) and 2 is thickness of line