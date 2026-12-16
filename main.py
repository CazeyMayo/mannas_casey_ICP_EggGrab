#This file was created by: Casey Mannas
#Content inspired by: Chris Bradfeild, Chris Cozort


'''
The game consists of three (four) basic components:
Input - keys, buttons, voice, mouse, touch, breath, movement, control stick
Process - input processed, 
Output - draw new frames, pixels, sound, haptics
(Store)
# I do solemnly swear to create concise and informative comments

GOALS: Avoid the Humans and get the eggs
RULES: When the players touch you you die
FEEDBACK: roar sound
FREEDOM: Can move where the want
'''

import pygame as pg
from os import path
from settings import *
from sprites import *
from utils import *


# the game class a blueprint for the whole game
class Game:
    def __init__(self):
        pg.init()
        try:
            pg.mixer.init()
        except:
            print('func didnt run')
        self.screen = pg.display.set_mode((WIDTH, HEIGHT))
        print('game class initialized')
        self.clock = pg.time.Clock()
        self.running = True
        self.playing = True
        
        self.ms = 0
        self.seconds = 0
        self.score = 0
        self.highscore = 0
        self.longest_time = 0

    def load_data(self, map):
        self.game_dir = path.dirname(__file__)
        self.game_save_file = path.join(self.game_dir, 'highscore.txt')
        self.img_dir = path.join(self.game_dir, 'images')
        ######################### sound handling ########################
        self.snd_dir = path.join(self.game_dir, 'sounds')
        self.backtrack_snd = pg.mixer.Sound(path.join(self.snd_dir, "Game_audio.mp3"))
        self.pickup_snd = pg.mixer.Sound(path.join(self.snd_dir, "egg_pickup.mp3"))
        self.roar_snd = pg.mixer.Sound(path.join(self.snd_dir, "shreks_roar.mp3"))
        self.map = Map(path.join(self.game_dir, map))

        try:
            with open(self.game_save_file, 'x', encoding='utf-8') as file:
                file.write('Hello World!')
            print('File made sucessfuly')
        except FileExistsError:
            print('File already exists')

        with open(self.game_save_file, 'r') as f:
            try:
                self.highscore = int(f.read())
                print('High score set')
                
            except:
                self.highscore = 0

    def new(self):
        # instantiate things here
        self.load_data('level1.txt')
        self.all_opening = pg.sprite.Group()
        self.all_player = pg.sprite.Group()
        self.all_sprites = pg.sprite.Group()
        self.all_walls = pg.sprite.Group()
        self.all_enemy = pg.sprite.Group()
        self.all_particles = pg.sprite.Group()
        self.all_eggs = pg.sprite.Group()
        self.all_ice = pg.sprite.Group()
        self.all_water = pg.sprite.Group()
        self.all_bush = pg.sprite.Group()
        self.all_Kaboom = pg.sprite.Group()
        self.all_Kaboom_Entity = pg.sprite.Group()
        self.all_Ammo = pg.sprite.Group()
        
        print(self.map.data)
        #makes all the things from the tilemap apear on screen
        for row, tiles in enumerate(self.map.data):
            for col, tile in enumerate(tiles):
                if tile == '1':
                    Wall(self, col, row)
                if tile == 'L':
                    Egg(self, col, row)
                if tile == 'I':
                    Ice(self, col, row)
                if tile == 'W':
                    Water(self, col, row)
                if tile == 'S':
                    Kaboom_Entity(self, col, row)
                if tile == 'A':
                    Ammo(self, col, row)
                if tile == 'E':
                    Enemy(self, col, row)
        for row, tiles in enumerate(self.map.data):
            for col, tile in enumerate(tiles):
                if tile == 'P':
                    self.player = Player(self, col, row)
        for row, tiles in enumerate(self.map.data):
            for col, tile in enumerate(tiles):
                if tile == 'B':
                    Bush(self, col, row)

        pg.mixer.music.load(path.join(self.snd_dir, "Game_audio.mp3"))
        pg.mixer.music.play(loops=-1)

    def run(self):
        self.playing == True
        while self.playing:
            # sets the delta time property and runs the tick function at FPS/1000
            self.dt = self.clock.tick(FPS) / 1000
            self.events() # this gets player input
            self.update() # this updates the game
            self.draw() # this draws sprites


    def events(self):
        for event in pg.event.get():
            if event.type == pg.QUIT:
                #puts highscores and longest time in a txt file
                with open(path.join(self.game_dir, self.game_save_file), 'w') as f:
                    f.write(str(self.score))
                if self.score > self.highscore:
                    with open(path.join(self.game_dir, self.game_save_file), 'w') as f:
                        f.write(str(self.score))
                with open(path.join(self.game_dir, self.game_save_file), 'w') as f:
                    f.write(str(self.time))
                if self.time > self.longest_time:
                    with open(path.join(self.game_dir, self.game_save_file), 'w') as f:
                        f.write(str(self.time))

                #checks states of the game
                if self.playing:
                    self.playing = False
                self.running = False
            if self.player.health < 0.25:
                g.playing = False

                #pause menu
                if event.type == pg.KEYDOWN:
                    if event.key == pg.K_ESCAPE:
                        print('getting key once')
                        print(self.player.eggs)
                        g.playing = False
                

    # this block of code handles processing of changes based on input
    def update(self):
        self.all_sprites.update()
        if self.player.eggs > 0:
            self.score = self.player.eggs
        if self.score > self.highscore:
            self.highscore = self.highscore
        self.ms += 1
        self.seconds = self.ms/60
        self.time = round(self.seconds)
    
    # draw text on screen anywhere 
    def draw_text(self, text, size, color, x, y):
        font_name = pg.font.match_font('arial')
        # instantiate the Font class
        font = pg.font.Font(font_name, size)
        text_surface = font.render(text, True, color)
        text_rect = text_surface.get_rect()
        text_rect.midtop = (x,y)
        self.screen.blit(text_surface, text_rect)

    def draw(self):
        #draws the screen
        self.screen.fill(BROWN)
        self.all_sprites.draw(self.screen)
        draw_health_bar(self.screen, 32, 32, self.player.health)
        self.draw_text("Frames per second: " + str(floor(1/self.dt) ), 24, ORANGE, WIDTH/2, HEIGHT/4)
        self.draw_text(f"Eggs grabbed: {self.player.eggs}", 24, ORANGE, WIDTH/2, HEIGHT/3)
        self.draw_text(f"Time: {self.time} seconds", 24, ORANGE, WIDTH/2, HEIGHT/2)

        pg.display.flip()

    def show_start_screen(self):
        # make the start screen
        pg.mixer.init()
        self.screen.fill(BLACK)
        self.draw_text("WASD To Move, F To Shoot (Be Carefull Tt Goes Quick)\n\n          Any Key To Play",  48, WHITE, WIDTH/2, HEIGHT/2)
        self.draw_text("Shooting is just something fun to do\n it doesn't have any effect on the game",  48, WHITE, WIDTH/2, 100)
        pg.display.flip()
        self.wait_for_key()

    def show_go_screen(self):
        #death screen  
        pg.mixer.init
        self.screen.fill(BLACK)
        self.draw_text("GAME OVER", 100, RED, WIDTH / 2, HEIGHT / 2)
        self.draw_text("Press Restart To Play Again", 75, WHITE, WIDTH / 2, HEIGHT * 3 / 4)
        pg.display.flip()
        self.wait_for_key()

    def wait_for_key(self):
        #waiting for the keys
        pg.event.wait()
        waiting = True
        while waiting:
            self.clock.tick(FPS)
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    waiting = False
                    self.quit()
                if event.type == pg.KEYUP:
                    waiting = False


    def quit(self):
        pg.quit()

if __name__ == "__main__":
    g = Game()

g.show_start_screen()

while True:
    g.new()
    g.run()
    g.show_go_screen()