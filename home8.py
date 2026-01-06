import pygame
from pygame.locals import * 
from OpenGL.GL import * 
from OpenGL.GLU import * 
from math import sin, cos 
# 1 لیطتسم   
def rectangle1(): 
     vertices = ( 
        (0.75 ,-4), 
        (0.75 ,0.25), 
        (-1,0.25 ), 
        (-1, -4) 
    ) 
     glBegin(GL_QUADS) 
     for vertex in vertices: 
        glVertex2fv(vertex) 
     glEnd()   
def rectangle2(): 
     vertices = ( 
        (2 ,-4), 
        (2,-2), 
        (-2,-2 ), 
        (-2, -4) 
    ) 
     glBegin(GL_QUADS) 
     for vertex in vertices: 
        glVertex2fv(vertex) 
     glEnd() 


def triangle(): 
    vertices = ( 
        (1 , 0.25), 
        (-1.25 , 0.25), 
        (-0.15 , 2.25) 
    ) 
    glBegin(GL_TRIANGLES) 
    for vertex in vertices: 
        glVertex2fv(vertex) 
    glEnd() 

def triangle2(): 
    vertices = ( 
        (0.95 , 0.3), 
        (-1.20 , 0.3), 
        (-0.15 , 2.15) 
    ) 
    glBegin(GL_TRIANGLES) 
    for vertex in vertices: 
        glVertex2fv(vertex) 
    glEnd()

def draw_lines():
    
    glBegin(GL_LINES)

    glVertex2f(0.8,0.5)
    glVertex2f(-1.1,0.5)

    glVertex2f(0.5,1)
    glVertex2f(-0.8,1)

    glVertex2f(0.25,1.5)
    glVertex2f(-0.57,1.5)

    glVertex2f(-0.05,2)
    glVertex2f(-0.27,2)

    glVertex2f(-0.15,2)
    glVertex2f(-0.15,1.5)

    glVertex2f(-0.35,1)
    glVertex2f(-0.35,1.5)

    glVertex2f(0,1)
    glVertex2f(0,1.5)

    glVertex2f(0.35,1)
    glVertex2f(0.35,1.3)

    glVertex2f(0.3,0.5)
    glVertex2f(0.3,1)

    glVertex2f(-0.2,0.5)
    glVertex2f(-0.2,1)

    glVertex2f(-0.6 ,0.5)
    glVertex2f(-0.6,1)

    glVertex2f(0.25,-1)
    glVertex2f(0.25,0)

    glVertex2f(0,-0.5)
    glVertex2f(0.5,-0.5)

    glEnd()

def rectangle3(): 
     vertices = ( 
        (-0.4 ,-1.9), 
        (-0.3,-2), 
        (-0.9,-2 ), 
        (-0.8, -1.9) 
    ) 
     glBegin(GL_QUADS) 
     for vertex in vertices: 
        glVertex2fv(vertex) 
     glEnd() 

def rectangle4(): 
     vertices = ( 
        (-0.4,-1.9), 
        (-0.4,0), 
        (-0.8,0 ), 
        (-0.8, -1.9) 
    ) 
     glLineWidth(2)
     glBegin(GL_LINE_LOOP) 
     for vertex in vertices: 
        glVertex2fv(vertex) 
     glEnd() 

def rectangle5(): 
     vertices = ( 
        (-0.5,-1.2), 
        (-0.5,-0.9), 
        (-0.4,-0.9 ), 
        (-0.4, -1.2) 
    ) 
     glLineWidth(2)
     glBegin(GL_QUADS) 
     for vertex in vertices: 
        glVertex2fv(vertex) 
     glEnd()

def rectangle7(): 
     vertices = ( 
        (-0.5,-1.2), 
        (-0.5,-0.9), 
        (-0.4,-0.9 ), 
        (-0.4, -1.2) 
    ) 
     glLineWidth(2)
     glBegin(GL_QUADS) 
     for vertex in vertices: 
        glVertex2fv(vertex) 
     glEnd() 



def rectangle9(): 
     vertices = ( 
        (0.5,-1), 
        (0.5,0), 
        (0,0 ), 
        (0, -1) 
    ) 
     glLineWidth(2)
     glBegin(GL_QUADS) 
     for vertex in vertices: 
        glVertex2fv(vertex) 
     glEnd() 
def main(): 
    pygame.init() 
    display = (900, 650) 
    pygame.display.set_mode(display, DOUBLEBUF | OPENGL) 
 
    # یدعب ود یامن میظنت 
    glMatrixMode(GL_PROJECTION) 

    #glLoadIdentity() 
    glOrtho(-2, 2, -3, 3, -2, 2)  # یدعب ود یامن میظنت 
    glMatrixMode(GL_MODELVIEW) 
    glLoadIdentity() 
    glClearColor(0.5,0.5,1.25,0)
 
    while True: 
        for event in pygame.event.get(): 
            if event.type == pygame.QUIT: 
                pygame.quit() 
                quit() 
         
        glClear(GL_COLOR_BUFFER_BIT)  # هحفص ندرک کاپ 
        glColor3f(0.55, 0.3 , 0.2)  # )زمرق( لیطتسم گنر 
        rectangle1()
        glColor3f(0, 1 , 0)
        rectangle2() 
        glColor3f(0.7, 0.30, 0)
        triangle()
        glColor3f(0.5, 0, 0)
        triangle2()
        glColor3f(0., 0, 0)
        
        rectangle3()
        rectangle4()
        rectangle5()
        rectangle7()
        glColor3f(0,0.3,0.8)
        rectangle9()
        glColor3f(0,0.6,0)
        draw_lines()
         
        pygame.display.flip()  # هب شیامن یناسرزور 
        pygame.time.wait(10) 
 
if __name__ == "__main__": 
    main()