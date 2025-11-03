from pico2d import *
import game_framework
import random
# 가마우지
# 새 크기 : 90, 속도 : 90km/h, 날개짓 : 2/s
# 새의 픽셀 크기 : 146 , 픽셀당 3cm, 새 크기 = 146*3cm = 438cm = 4.38m
BIRD_SIZE = (90 / 438)
# 새의 속도
PIXEL_PER_METER = (1.0 / 0.03) # 10 pixel 30 cm
FLY_SPEED_KMPH = 90.0 # Km / Hour
FLY_SPEED_MPM = (FLY_SPEED_KMPH * 1000.0 / 60.0)
FLY_SPEED_MPS = (FLY_SPEED_MPM / 60.0)
FLY_SPEED_PPS = (FLY_SPEED_MPS * PIXEL_PER_METER)
# 새의 날개짓
TIME_PER_ACTION = 0.5
ACTION_PER_TIME = 1.0 / TIME_PER_ACTION
FRAMES_PER_ACTION = 14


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
        self.frame = (self.frame + FRAMES_PER_ACTION * ACTION_PER_TIME * game_framework.frame_time) % 14
        self.x += self.dir * FLY_SPEED_PPS * game_framework.frame_time
        if self.x < 100:
            self.dir = 1
        elif self.x > 1500:
            self.dir = -1

    def draw(self):
        if self.dir == 1:
            self.image.clip_draw(*self.action[int(self.frame)], self.x, self.y, self.action[int(self.frame)][2] * BIRD_SIZE, self.action[int(self.frame)][3] * BIRD_SIZE)
        else:
            self.image.clip_composite_draw(*self.action[int(self.frame)], 0, 'h', self.x, self.y, self.action[int(self.frame)][2] * BIRD_SIZE, self.action[int(self.frame)][3] * BIRD_SIZE)
