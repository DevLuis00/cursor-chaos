import tkinter as tk
import pyautogui
import math
import random
from PIL import Image, ImageTk

class Explosion:
    def __init__(self, c, x, y):
        self.c = c
        self.x = x
        self.y = y
        self.frame = 0
        self.max_frames = 20
        self.elements = []
        
        self.core = c.create_oval(x-5, y-5, x+5, y+5, 
                                  fill='#FFFF00', outline='')
        
        for i in range(2):
            wave = {
                'id': c.create_oval(x-3, y-3, x+3, y+3, 
                                   fill='', outline='#FFA500', width=2),
                'delay': i * 2
            }
            self.elements.append(wave)
        
        self.fragments = []
        for i in range(8):
            angle = (i / 8) * 2 * math.pi
            speed = random.uniform(2, 3.5)
            fragment = {
                'id': c.create_line(x, y, x, y, 
                                   fill='#FF6B35', width=2),
                'x': x,
                'y': y,
                'vx': math.cos(angle) * speed,
                'vy': math.sin(angle) * speed,
                'length': random.randint(6, 12)
            }
            self.fragments.append(fragment)
        
        self.smoke = []
        for i in range(4):
            angle = (i / 4) * 2 * math.pi
            dist = random.randint(3, 8)
            sx = x + math.cos(angle) * dist
            sy = y + math.sin(angle) * dist
            smoke = {
                'id': c.create_oval(sx-4, sy-4, sx+4, sy+4,
                                   fill='#CCCCCC', outline=''),
                'x': sx,
                'y': sy,
                'vx': math.cos(angle) * 1.0,
                'vy': math.sin(angle) * 1.0,
                'size': 4
            }
            self.smoke.append(smoke)
    
    def update(self):
        self.frame += 1
        progress = self.frame / self.max_frames
        
        if progress >= 1:
            self.c.delete(self.core)
            for wave in self.elements:
                self.c.delete(wave['id'])
            for frag in self.fragments:
                self.c.delete(frag['id'])
            for s in self.smoke:
                self.c.delete(s['id'])
            return False
        
        if progress < 0.5:
            size = 5 + progress * 15
            self.c.coords(self.core,
                         self.x - size, self.y - size,
                         self.x + size, self.y + size)
            if progress < 0.2:
                self.c.itemconfig(self.core, fill='#FFFF00')
            elif progress < 0.35:
                self.c.itemconfig(self.core, fill='#FFA500')
            else:
                self.c.itemconfig(self.core, fill='#FF6B35')
        else:
            self.c.itemconfig(self.core, fill='')
        
        for wave in self.elements:
            if self.frame > wave['delay']:
                wave_progress = (self.frame - wave['delay']) / self.max_frames
                size = wave_progress * 35
                self.c.coords(wave['id'],
                            self.x - size, self.y - size,
                            self.x + size, self.y + size)
                opacity = 1 - wave_progress
                if opacity < 0.3:
                    self.c.itemconfig(wave['id'], outline='')
        
        for frag in self.fragments:
            frag['x'] += frag['vx']
            frag['y'] += frag['vy']
            frag['vx'] *= 0.92
            frag['vy'] *= 0.92
            
            ex = frag['x'] + frag['vx'] * frag['length'] / 3
            ey = frag['y'] + frag['vy'] * frag['length'] / 3
            
            self.c.coords(frag['id'], frag['x'], frag['y'], ex, ey)
            
            if progress > 0.7:
                self.c.itemconfig(frag['id'], fill='')
        
        for s in self.smoke:
            s['x'] += s['vx']
            s['y'] += s['vy']
            s['size'] += 0.4
            s['vx'] *= 0.95
            s['vy'] *= 0.95
            
            self.c.coords(s['id'],
                         s['x'] - s['size'], s['y'] - s['size'],
                         s['x'] + s['size'], s['y'] + s['size'])
            
            if progress > 0.5:
                fade = 1 - (progress - 0.5) * 2
                if fade < 0.2:
                    self.c.itemconfig(s['id'], fill='')
        
        return True

class Ball:
    def __init__(self, c, x, y, i):
        self.c = c
        self.x = x
        self.y = y
        self.r = 15
        self.v = 3
        self.id = c.create_image(x, y, image=i)
        self.cd = 0

    def u(self, tx, ty, bs):
        dx = tx - self.x
        dy = ty - self.y
        d = math.hypot(dx, dy)
        if d:
            mx = dx / d * self.v
            my = dy / d * self.v
            for b in bs:
                if b != self:
                    bx = self.x - b.x
                    by = self.y - b.y
                    dist = math.hypot(bx, by)
                    if 0 < dist < 50:
                        f = (50 - dist) / 50 * 2.5
                        mx += bx / dist * f
                        my += by / dist * f
            self.x += mx
            self.y += my
            self.x = max(self.r, min(self.c.winfo_width() - self.r, self.x))
            self.y = max(self.r, min(self.c.winfo_height() - self.r, self.y))
            self.c.coords(self.id, self.x, self.y)
        self.cd = max(0, self.cd - 1)

    def hit(self, tx, ty):
        return math.hypot(self.x - tx, self.y - ty) < self.r and self.cd == 0

r = tk.Tk()
w = r.winfo_screenwidth()
h = r.winfo_screenheight()
r.geometry(f"{w}x{h}+0+0")
r.overrideredirect(True)
r.attributes('-topmost', True)
r.attributes('-transparentcolor', 'black')
r.config(bg='black')

c = tk.Canvas(r, bg='black', highlightthickness=0)
c.pack(fill=tk.BOTH, expand=True)

img = Image.open("imagen.png").resize((100, 100))
img = ImageTk.PhotoImage(img)

balls = [Ball(c, w // 2, h // 2, img)]
explosions = []

def loop():
    x, y = pyautogui.position()
    
    explosions[:] = [e for e in explosions if e.update()]
    
    for b in balls:
        b.u(x, y, balls)
        if b.hit(x, y) and len(balls) < 1000:
            explosions.append(Explosion(c, b.x, b.y))
            
            for _ in range(20):
                a = random.random() * 6.28
                d = random.randint(80, 150)
                nx = b.x + math.cos(a) * d
                ny = b.y + math.sin(a) * d
                if all(math.hypot(nx - o.x, ny - o.y) >= 60 for o in balls):
                    balls.append(Ball(c, nx, ny, img))
                    b.cd = 30
                    break
    
    r.after(16, loop)

loop()
r.mainloop()