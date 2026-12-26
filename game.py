import pgzrun 
from time import time 
from random import randint 
WIDTH=700
HEIGHT=700
TITLE="Space Shot Game"
satellites=[]
lines=[]
number_of_satellites=15
next_satellite=0
start_time=0
end_time=0
total_time=0


def create_satellite():
    global start_time
    for i in range(15):
        sa=Actor("satellite")
        sa.pos=randint(40,660),randint(40,660)
        satellites.append(sa)
    start_time=time()

def draw():
    screen.blit("background",(0,0))
    num=1
    for satellite in satellites:
        screen.draw.text(str(num,(satellites.pos[0]+20,satellites.pos[1])))
        satellite.draw()
        num=num+1

    for line in lines:
        screen.draw.line(line[0],line[1],(255,255,255))

    if  next_satellite < number_of_satellites:
        total_time=time()-start_time
        screen.draw.text(str(round(total_time,2)),(670,30),fontsize=20)

    else:
        screem.draw.text(str(round(total_time,2)),(670,30),fontsize=2)

def on_mouse_down(pos):
    global next_satellite,lines
    if next_satellite < number_of_satellites:
        if satellites[next_satellite].collidepoint(pos):
            if next_satellite: 
                lines.append((satellites[next_satellite-1].pos,satellites[next_satellite].pos))
            next_satellite=next_satellite+1
        else :
            lines=[]
            next_satellite=0
    

pgzrun.go()