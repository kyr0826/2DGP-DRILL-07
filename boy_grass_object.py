from pico2d import *
import random

class Boy:
    def __init__(self):
        self.x = random.randint(50, 600)
        self.frame = random.randint(0, 7)
        self.image = load_image('run_animation.png')

    def update(self):
        self.frame = (self.frame + 1) % 8
        self.x += 5

    def draw(self):
        self.image.clip_draw(self.frame * 100, 0, 100, 100, self.x, 86)

class Grass:
    def __init__(self):
        self.image = load_image('grass.png')

    def draw(self):
        self.image.draw(400, 30)

    def update(self):
        pass

class Zombie:
    def __init__(self):
        self.frame = 0
        self.image = load_image('zombie_run_animation.png')
        self.x, self.y = 20, 170

    def update(self):
        self.frame = (self.frame + 1) % 10
        self.x += 5

    def draw(self):
        frame_width = self.image.w // 10
        frame_height = self.image.h
        self.image.clip_draw(self.frame * frame_width,0, frame_width, frame_height,
                             self.x, self.y, frame_width// 2, frame_height// 2)

class BigBall:
    def __init__(self):
        self.x = random.randint(20, 780)
        self.y = 599
        self.image = load_image('ball41x41.png')
        self.speed = random.randint(5, 15)

    def update(self):
        self.y -= self.speed
        if self.y < 60 :
            self.y = 60

    def draw(self):
        self.image.draw(self.x, self.y)

class SmallBall:
    def __init__(self):
        self.x = random.randint(10, 790)
        self.y = 599
        self.image = load_image('ball21x21.png')
        self.speed = random.randint(5, 15)

    def update(self):
        self.y -= self.speed
        if self.y < 50:
            self.y = 50

    def draw(self):
        self.image.draw(self.x, self.y)

def spawn_balls():
    global world

    balls = [BigBall() if random.randint(0,100) % 2 == 0 else SmallBall() for _ in range(20)]
    world += balls
    pass


def reset_world():
    global running, world

    running = True
    world = []

    world.append(Grass())
    team = [ Boy() for i in range(11) ]

    world += team

    world.append(Zombie())
    
    spawn_balls()

def update_world():
    for o in world:
        o.update()

def render_world():
    clear_canvas()
    for o in world:
        o.draw()
    update_canvas()

def handle_events():
    global running
    events = get_events()
    for event in events:
        if event.type == SDL_QUIT:
            running = False
        elif event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            running = False
# =================

open_canvas()

# 초기화
reset_world()

running = True
while running:
    handle_events()

    # 게임 로직
    update_world()

    # 렌더링
    render_world()
    delay(0.05)

close_canvas()