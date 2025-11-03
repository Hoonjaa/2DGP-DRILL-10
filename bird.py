from pico2d import *
import random
# 새 크기 : 35, 속도 : 97km/h, 날개짓 : 6/s
class Bird:
    image = None
    def __init__(self):
        if Bird.image == None:
            Bird.image = load_image('bird_anmation.png')
        self.frame = 0
        self.dir = 1
        self.x = random.randint(200, 1400)
        self.y = random.randint(400, 550)


