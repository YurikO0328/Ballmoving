import pgzrun
import random
WIDTH=500
HEIGHT=500
GRAVITY=2000


color1=random.randint(0,255)
color2=random.randint(0,255)
color3=random.randint(0,255)
class Ball():
    def __init__(self,initial_x,initial_y):
        
        self.x=initial_x
        self.y=initial_y
        self.vx=200
        self.vy=0
        self.radius=30

    def draw(self):
        pos=(self.x,self.y)
        screen.draw.filled_circle(pos,self.radius,(color1,color2,color3))

ball=Ball(200,200)

def draw():
    screen.clear()
    ball.draw()
    

def update(dt):
    uy=ball.vy
    ball.vy+= GRAVITY *dt
    ball.y+= (uy+ball.vy) * 0.5 * dt

    if ball.y> HEIGHT-ball.radius:
        ball.y= HEIGHT-ball.radius
        ball.vy=-ball.vy*0.09
        ball.x+=ball.vx*dt
    if ball.x > WIDTH - ball.radius or ball.x< ball.radius:
        ball.vx=-ball.vx


def on_down_key():
    if key == key.SPACE:
        ball.vy=-500







pgzrun.go()