import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *
from math import pi , cos ,sin

def draw_fake_room():
    glBegin(GL_QUADS)

    # دیوار عقب
    glColor3f(0.3, 0.8, 0.3)
    glVertex2f(-35, 50)
    glVertex2f(-35, -10)
    glVertex2f(30, -10)
    glVertex2f(30, 50)

    # دیوار چپ
    glColor3f(0, 0.7, 0)
    glVertex2f(-50, -45)
    glVertex2f(-25,-10)
    glVertex2f(-25, 50)
    glVertex2f(-50, 50)



    # دیوار راست
    glColor3f(0, 0.7, 0)
    glVertex2f(50, -40)
    glVertex2f(50, 50)
    glVertex2f(30, 50)
    glVertex2f(30, -10)

    glEnd()

def draw_room():
    glBegin(GL_POLYGON)

    # کف
    glColor3f(0.6, 0.3, 0)
    glVertex2f(-50, -50)
    glVertex2f(50, -50)
    glVertex2f(50,-40)
    glVertex2f(30, -10)
    glVertex2f(-25, -10)
    glVertex2f(-50,-45)
    

    glEnd()


def draw_left_wall_door():
    # رنگ در قهوه‌ای تیره
    glColor3f(0.5, 0.29, 0.1)
    glBegin(GL_QUADS)
    # مختصات در روی دیوار سمت چپ (مثلا پایین دیوار)
    glVertex2f(-30, -18)
    glVertex2f(-30, 20)
    glVertex2f(-40,20 )
    glVertex2f(-40, -31)
    glEnd()

    # قاب در (اختیاری)
    glColor3f(0.3, 0.15, 0.05)
    glLineWidth(3)
    glBegin(GL_LINE_LOOP)
    glVertex2f(-30, -18)
    glVertex2f(-30, 20)
    glVertex2f(-40, 20)
    glVertex2f(-40, -31)
    glEnd()


    glColor3f(0.3,0.15,0.05)
    glBegin(GL_QUADS)
    glVertex2f(-40,-5)
    glVertex2f(-40,-10)
    glVertex2f(-38,-10)
    glVertex2f(-38,-5)
    glEnd()

def draw_window():
    glColor3f(0, 0.1, 0.9)
    rectangle1(10, 25, 5, 25)
    glColor3f(0.2, 0.2, 0.2)
    glBegin(GL_LINES)
    glVertex2f(18, 25)
    glVertex2f(18, 5)
    glVertex2f(10, 15)
    glVertex2f(25, 15)
    glEnd()

def rectangle1(x1,x2,y1,y2): 
     vertices = ( 
        (x1 ,y1), 
        (x1 ,y2), 
        (x2, y2), 
        (x2, y1) 
    ) 
     glBegin(GL_QUADS) 
     for vertex in vertices: 
        glVertex2fv(vertex) 
     glEnd()

def draw_tv():
    glPushMatrix()
    glTranslatef(-5,-10,0)
    # بدنه تلویزیون (صفحه مشکی)
    glColor3f(0.05, 0.05, 0.05)
    rectangle1(-12, 12, 7, 20)  # ↓ پایین‌تر آورده شد

    # نور روی صفحه
    glColor3f(0.0, 0.0, 0.3)
    rectangle1(-11, 11, 8, 19)

    # پایه تلویزیون
    glColor3f(0.2, 0.2, 0.2)
    rectangle1(-2, 2, 5, 7)
    glPopMatrix()

def draw_sofa():
    # نشیمن‌گاه (زاویه‌دار برای نمایش پرسپکتیو)
    glColor3f(0.8, 0.3, 0.3)
    glBegin(GL_QUADS)
    glVertex2f(30, -40)
    glVertex2f(30, -25)
    glVertex2f(48, -25)
    glVertex2f(48, -40)
    glEnd()

    # پشتی مبل (موازی با نشیمن، بالاتر)
    glColor3f(0.8, 0.3, 0.3)
    glBegin(GL_QUADS)
    glVertex2f(39, -25)
    glVertex2f(48, -25)
    glVertex2f(48, -10)
    glVertex2f(42, -10)
    glEnd()

    # دسته جلویی مبل
    glColor3f(0.8, 0.1, 0.1)
    glBegin(GL_QUADS)
    glVertex2f(42, -10)
    glVertex2f(48, -10)
    glVertex2f(35, 2)
    glVertex2f(33, 0)
    glEnd()

    # دسته پشتی مبل
    glColor3f(0.7,0.2,0.2)
    glBegin(GL_QUADS)
    glVertex2f(33, 0)
    glVertex2f(42, -10)
    glVertex2f(39, -25)
    glVertex2f(30, -10)
    glEnd()

    glColor3f(0.9,0.1,0.1)
    glBegin(GL_QUADS)
    glVertex2f(30,-25)
    glVertex2f(39,-25)
    glVertex2f(30,-10)
    glVertex2f(25,-10)
    glEnd()

    glColor3f(0.7,0.3,0.3)
    glBegin(GL_QUADS)
    glVertex2f(30,-40)
    glVertex2f(30,-25)
    glVertex2f(25,-10)
    glVertex2f(25,-18)
    glEnd()


def draw_tv_table():
    glPushMatrix()
    glTranslatef(-5,-10,0)
    # صفحه روی میز
    glColor3f(0.4, 0.2, 0)
    rectangle1(-14, 14, 4, 6)  # کمی بزرگ‌تر از خود تلویزیونه

    # پایه‌های میز (سمت چپ و راست)
    glColor3f(0.3, 0.15, 0)
    glBegin(GL_QUADS)
    # پایه چپ
    glVertex2f(-12, 0)
    glVertex2f(-12, 4)
    glVertex2f(-10, 4)
    glVertex2f(-10, 0)
    
    # پایه راست
    glVertex2f(10, 0)
    glVertex2f(10, 4)
    glVertex2f(12, 4)
    glVertex2f(12, 0)
    glEnd()

    # بدنه وسط میز (مثل کشو یا کمد)
    glColor3f(0.5, 0.25, 0.1)
    rectangle1(-10, 10, 0, 4)

    # خط وسط (دو کشو)
    glColor3f(0.2, 0.1, 0.05)
    glLineWidth(1)
    glBegin(GL_LINES)
    glVertex2f(0, 0)
    glVertex2f(0, 4)
    glEnd()
    glPopMatrix()

def draw_carpet():
    glPushMatrix()
    glTranslatef(0,10,0)
    # بدنه اصلی فرش
    glColor3f(0.9, 0.5, 0.2)  # رنگ نارنجی-قهوه‌ای
    glBegin(GL_QUADS)
    glVertex2f(-18, -45)
    glVertex2f(-15, -30)
    glVertex2f(15, -30)
    glVertex2f(18, -45)
    glEnd()

    # حاشیه داخلی
    glColor3f(0.5, 0.2, 0)
    glLineWidth(2)
    glBegin(GL_LINE_LOOP)
    glVertex2f(-18, -45)
    glVertex2f(-15, -30)
    glVertex2f(15, -30)
    glVertex2f(18, -45)
    glEnd()

    # چند طرح ساده وسط فرش (نقاط تزئینی)
    glColor3f(0.2, 0.1, 0)
    glPointSize(4)
    glBegin(GL_POINTS)
    glVertex2f(-10, -37)
    glVertex2f(0, -37)
    glVertex2f(10, -37)
    glEnd()
    glPopMatrix()

def main1():
    pygame.init()
    pygame.display.set_mode((800, 600), DOUBLEBUF | OPENGL)
    pygame.display.set_caption("اتاق ساده‌شده سه‌بعدی")

    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluOrtho2D(-50, 50, -50, 50)

    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False

        glClearColor(0, 0, 0, 1)
        glClear(GL_COLOR_BUFFER_BIT)

        draw_fake_room()
        draw_room()
        draw_left_wall_door()
        draw_window()
        draw_tv()
        draw_sofa()
        draw_carpet()
        draw_tv_table()
        pygame.display.flip()
        pygame.time.wait(10)

    pygame.quit()

if __name__ == "__main__":
    main1()
