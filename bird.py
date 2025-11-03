from pico2d import *
# 새 크기 : 35, 속도 : 97km/h
class Bird:
    image = None
    def __init__(self):
        if Bird.image == None:
            Bird.image = load_image('bird_anmation.png')


