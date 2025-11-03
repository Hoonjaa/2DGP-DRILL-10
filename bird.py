from pico2d import *
import random
# 새 크기 : 35, 속도 : 97km/h, 날개짓 : 6/s
class Bird:
    image = None
    def __init__(self):
        if Bird.image == None:
            Bird.image = load_image('bird_animation.png')
        self.frame = 0
        self.dir = 1
        self.x = random.randint(200, 1400)
        self.y = random.randint(400, 550)
        self.action = ((34,362,146,143),(216,363,146,141),(398,364,146,130),(555,366,171,122),(728,369,182,88),
                       (34,171,146,118),(216,166,146,124),(398,170,146,120),(580,180,146,109),(762,177,146,110),
                       (34,6,146,108),(216,6,146,106),(376,23,168,88),(546,22,180,114))

    def update(self):
        self.frame = (self.frame + 1) % 14

    def draw(self):
        if self.dir == 1:
            self.image.clip_draw(*self.action[self.frame], self.x, self.y)
        else:
            self.image.clip_composite_draw(*self.action[self.frame], 0, 'h', self.x, self.y)
