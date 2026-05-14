import pygame
import sys
import os
import math
import random

pygame.init()

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("The Chloe Game")
clock = pygame.time.Clock()

BASE = r"C:\Users\danie\OneDrive\Desktop\aigame"

def load_font(size):
    try:
        return pygame.font.Font(os.path.join(BASE, "minecraftia", "Minecraftia-Regular.ttf"), size)
    except:
        return pygame.font.SysFont("Arial", size)

font_small = load_font(14)
font_med   = load_font(16)
font_large = load_font(32)
font_title = load_font(48)

WHITE=( 255,255,255); BLACK=(0,0,0);     RED=(220,50,50)
YELLOW=(255,220,0);   GREEN=(34,139,34); DARK_GREEN=(0,80,0)
BLUE=(70,130,180);    LIGHT_BLUE=(135,206,235)
BROWN=(101,67,33);    SKIN=(255,200,150); GRAY=(150,150,150)
DARK_GRAY=(50,50,50); ORANGE=(255,140,0); GOLD=(255,215,0)
PINK=(255,182,193);   DARK_BLUE=(20,20,60)

GROUND_Y = 580

def load_image(path, size=None):
    try:
        img = pygame.image.load(path).convert_alpha()
        if size: img = pygame.transform.scale(img, size)
        return img
    except:
        return None

def remove_bg(img, bg, tol=40):
    if img is None: return None
    img = img.convert_alpha()
    for x in range(img.get_width()):
        for y in range(img.get_height()):
            r,g,b,a = img.get_at((x,y))
            if abs(r-bg[0])<tol and abs(g-bg[1])<tol and abs(b-bg[2])<tol:
                img.set_at((x,y),(0,0,0,0))
    return img

# Assets
bg_grass   = load_image(os.path.join(BASE,"Nature Landscapes Free Pixel Art","nature_1","orig.png"),    (SCREEN_WIDTH,SCREEN_HEIGHT))
bg_forest  = load_image(os.path.join(BASE,"Nature Landscapes Free Pixel Art","nature_1","origbig.png"), (SCREEN_WIDTH,SCREEN_HEIGHT))
bg_desert  = load_image(os.path.join(BASE,"Nature Landscapes Free Pixel Art","nature_2","orig.png"),    (SCREEN_WIDTH,SCREEN_HEIGHT))
bg_jungle  = load_image(os.path.join(BASE,"Free Pixel Art Forest","1.png"),                             (SCREEN_WIDTH,SCREEN_HEIGHT))
bg_dungeon = load_image(os.path.join(BASE,"Pixelart Grasslands","Pixelart Grasslands","DirtBackgroundTiles.png"),(SCREEN_WIDTH,SCREEN_HEIGHT))
grass_tile = load_image(os.path.join(BASE,"Pixelart Grasslands","Pixelart Grasslands","GrassTiles.png"))
dirt_tile  = load_image(os.path.join(BASE,"Pixelart Grasslands","Pixelart Grasslands","DirtTiles.png"))
shepherd_img = remove_bg(load_image(os.path.join(BASE,"german.jpg"),(80,60)),(211,211,211),40)
moshi_img    = remove_bg(load_image(os.path.join(BASE,"moshi.png"),(60,60)),(113,152,141),40)
skeleton_img = load_image(os.path.join(BASE,"skelton.png"),(180,60))
wizard_img   = remove_bg(load_image(os.path.join(BASE,"wizzy.jpg"),(80,100)),(255,255,255),40)

# Draw functions
def draw_bg(surface, img, fallback):
    if img: surface.blit(img,(0,0))
    else:   surface.fill(fallback)

def draw_ground(surface, gc=(34,139,34), dc=(101,67,33)):
    pygame.draw.rect(surface,gc,(0,GROUND_Y,SCREEN_WIDTH,20))
    pygame.draw.rect(surface,dc,(0,GROUND_Y+20,SCREEN_WIDTH,SCREEN_HEIGHT-GROUND_Y-20))
    if grass_tile:
        th=grass_tile.get_height()
        gt=pygame.transform.scale(grass_tile,(max(1,int(grass_tile.get_width()*20/th)),20))
        for x in range(0,SCREEN_WIDTH,gt.get_width()): surface.blit(gt,(x,GROUND_Y))
    if dirt_tile:
        th=dirt_tile.get_height()
        dt=pygame.transform.scale(dirt_tile,(max(1,int(dirt_tile.get_width()*20/th)),20))
        for x in range(0,SCREEN_WIDTH,dt.get_width()): surface.blit(dt,(x,GROUND_Y+20))

def draw_player(surface,x,y,right=True,sword=False):
    x,y=int(x),int(y)
    pygame.draw.rect(surface,BROWN,(x+3,y-5,24,12))
    pygame.draw.rect(surface,BROWN,(x+2,y,5,14))
    pygame.draw.rect(surface,BROWN,(x+23,y,5,14))
    pygame.draw.rect(surface,SKIN,(x+6,y,18,16))
    pygame.draw.rect(surface,BLACK,(x+9,y+5,3,3))
    pygame.draw.rect(surface,BLACK,(x+18,y+5,3,3))
    pygame.draw.rect(surface,YELLOW,(x+2,y+16,26,18))
    pygame.draw.rect(surface,SKIN,(x-3,y+16,7,14))
    pygame.draw.rect(surface,SKIN,(x+26,y+16,7,14))
    pygame.draw.rect(surface,BLUE,(x+3,y+34,10,16))
    pygame.draw.rect(surface,BLUE,(x+17,y+34,10,16))
    pygame.draw.rect(surface,WHITE,(x+1,y+48,13,6))
    pygame.draw.rect(surface,WHITE,(x+16,y+48,13,6))
    if sword:
        if right:
            pygame.draw.rect(surface,GRAY,(x+30,y+20,30,5))
            pygame.draw.rect(surface,BROWN,(x+25,y+18,8,9))
            pygame.draw.rect(surface,GOLD,(x+23,y+20,8,5))
        else:
            pygame.draw.rect(surface,GRAY,(x-28,y+20,30,5))
            pygame.draw.rect(surface,BROWN,(x-5,y+18,8,9))
            pygame.draw.rect(surface,GOLD,(x-3,y+20,8,5))

def draw_shepherd(surface,x,y,name=""):
    x,y=int(x),int(y)
    if shepherd_img:
        surface.blit(shepherd_img,(x,y))
    else:
        pygame.draw.rect(surface,ORANGE,(x+10,y+10,50,30))
        pygame.draw.rect(surface,ORANGE,(x+40,y,25,20))
    if name:
        lbl=font_small.render(name,True,YELLOW)
        surface.blit(lbl,(x+5,y-20))

def draw_moshi(surface,x,y,name=""):
    x,y=int(x),int(y)
    if moshi_img:
        surface.blit(moshi_img,(x,y))
    else:
        pygame.draw.rect(surface,(180,120,60),(x+5,y+5,40,35))
    if name:
        lbl=font_small.render(name,True,YELLOW)
        surface.blit(lbl,(x+5,y-20))

def draw_skeleton(surface,x,y):
    x,y=int(x),int(y)
    if skeleton_img:
        frame=pygame.Surface((60,60),pygame.SRCALPHA)
        frame.blit(skeleton_img,(0,0),(0,0,60,60))
        surface.blit(frame,(x,y))
    else:
        pygame.draw.circle(surface,WHITE,(x+15,y+8),8)
        pygame.draw.rect(surface,WHITE,(x+10,y+16,10,20))

def draw_wizard(surface,x,y,hp=10):
    x,y=int(x),int(y)
    if wizard_img: surface.blit(wizard_img,(x,y))
    else:
        pygame.draw.polygon(surface,BLUE,[(x+25,y),(x+5,y+30),(x+45,y+30)])
        pygame.draw.rect(surface,BLUE,(x+5,y+30,40,50))
    bw=80
    pygame.draw.rect(surface,RED,(x-5,y-15,bw,8))
    pygame.draw.rect(surface,GREEN,(x-5,y-15,int(bw*hp/10),8))
    pygame.draw.rect(surface,WHITE,(x-5,y-15,bw,8),1)
    surface.blit(font_small.render("Daniel",True,RED),(x-5,y-30))

def draw_sword_pickup(surface,x,y,bob):
    gy=y+int(math.sin(bob*0.05)*4)
    pygame.draw.rect(surface,GRAY,(x,gy+5,40,6))
    pygame.draw.rect(surface,BROWN,(x+15,gy,10,10))
    pygame.draw.rect(surface,GOLD,(x+13,gy+4,14,6))
    glow=pygame.Surface((60,30),pygame.SRCALPHA)
    pygame.draw.ellipse(glow,(255,255,100,60),(0,0,60,30))
    surface.blit(glow,(x-10,gy-2))

def draw_arrow(surface,x,y,t):
    off=int(math.sin(t*0.1)*6)
    pygame.draw.polygon(surface,YELLOW,[(x+off,y),(x+off-15,y-10),(x+off-15,y+10)])
    pygame.draw.rect(surface,YELLOW,(x+off-40,y-4,25,8))

def draw_crate(surface,x,y):
    pygame.draw.rect(surface,BROWN,(x,y,40,40))
    pygame.draw.rect(surface,(150,100,50),(x,y,40,40),3)
    pygame.draw.line(surface,(150,100,50),(x,y+20),(x+40,y+20),2)
    pygame.draw.line(surface,(150,100,50),(x+20,y),(x+20,y+40),2)
    pygame.draw.rect(surface,GOLD,(x+16,y+16,8,8))

def draw_hit(surface,x,y):
    for i in range(8):
        a=math.radians(i*45)
        pygame.draw.line(surface,YELLOW,(x,y),(x+int(math.cos(a)*20),y+int(math.sin(a)*20)),3)

def draw_lightning(surface,x1,y1,x2,y2):
    pygame.draw.line(surface,(200,200,255),(x1,y1),(x2,y2),3)
    pygame.draw.line(surface,WHITE,(x1,y1),(x2,y2),1)

def draw_hp(surface,hp,maxhp):
    for i in range(maxhp):
        c=RED if i<hp else DARK_GRAY
        pygame.draw.rect(surface,c,(20+i*28,20,22,22),border_radius=4)
        pygame.draw.rect(surface,WHITE,(20+i*28,20,22,22),1,border_radius=4)
    surface.blit(font_small.render("HP",True,WHITE),(20,46))

def draw_dialogue(surface,text,click_dismiss=False):
    box=pygame.Rect(60,SCREEN_HEIGHT-105,SCREEN_WIDTH-120,85)
    bg=pygame.Surface((box.w,box.h),pygame.SRCALPHA)
    bg.fill((0,0,0,200))
    surface.blit(bg,(box.x,box.y))
    pygame.draw.rect(surface,GOLD,box,2,border_radius=6)
    words=text.split(); line=""; lines=[]
    for w in words:
        t=line+w+" "
        if font_med.size(t)[0]<box.w-30: line=t
        else: lines.append(line); line=w+" "
    lines.append(line)
    for i,l in enumerate(lines[:3]):
        surface.blit(font_med.render(l.strip(),True,WHITE),(box.x+15,box.y+10+i*26))
    if click_dismiss:
        hint=font_small.render("[ click to continue ]",True,GOLD)
        surface.blit(hint,(box.x+box.w-hint.get_width()-10,box.y+box.h-18))

def draw_hearts(surface,hearts):
    for h in hearts:
        hx,hy=int(h[0]),int(h[1])
        pygame.draw.circle(surface,RED,(hx,hy),8)
        pygame.draw.circle(surface,RED,(hx+10,hy),8)
        pygame.draw.polygon(surface,RED,[(hx-8,hy+5),(hx+18,hy+5),(hx+5,hy+20)])

# States
S_TITLE="title"; S_GRASS="grass"; S_FOREST="forest"; S_DESERT="desert"
S_JUNGLE="jungle"; S_DUNGEON="dungeon"; S_BOSS="boss"; S_LETTER="letter"; S_ENDING="ending"

state="title"; tick=0

# Player
px=100.0; py=float(GROUND_Y-54); pvy=0.0; on_ground=True
facing_r=True; has_sword=False; sword_x=500; sword_y=GROUND_Y-22
hit_timer=0; player_hp=5; player_maxhp=5; p_dead=False; dead_timer=0
player_hit_flash=0  # red flash when skeleton hits player

# Dogs
dogs=[]

# Dialogue (auto timed - no enter needed)
dlg_text=""; dlg_timer=0; dlg_active=False; dlg_click_dismiss=False

def show_dlg(text, frames=250, click_to_dismiss=False):
    global dlg_text, dlg_timer, dlg_active, dlg_click_dismiss
    dlg_text=text; dlg_timer=frames; dlg_active=True; dlg_click_dismiss=click_to_dismiss

# Arrow
arrow_on=False

# Flags
sword_picked=False
sword_hint_shown=False
intro_shown=False

# Skeletons
skels=[]; skel_hp={}

# Boss
boss_hp=10; boss_x=900.0; boss_y=float(GROUND_Y-104)
boss_alive=True; crate_drop=False; crate_hit=False
spell_timer=0; spell_on=False; spell_x=0; spell_y=0; ltng_timer=0

# Hearts
hearts=[]

# Transition
trans=False; t_alpha=0; t_dir=1; next_state=None

# Letter
letter_lines=[
    "My Dearest Chloe,","",
    "I am so sorry for hurting you earlier and",
    "not being there when you needed me.",
    "You truly are my angel, and seeing you cry",
    "was not worth the suffering I feel now.","",
    "I apologise for my foul language earlier.",
    "As you know, I do not swear on a daily basis,",
    "and I deeply regret it.","",
    "I therefore surrender the argument",
    "and call upon peace.","",
    "I love you more than words can say.","",
    "Forever yours,  Daniel  <3",
]

def reset_player():
    global px,py,pvy,on_ground,facing_r
    px=100.0; py=float(GROUND_Y-54); pvy=0.0; on_ground=True; facing_r=True

def start_trans(to):
    global trans,t_alpha,t_dir,next_state
    if not trans: trans=True; t_alpha=0; t_dir=1; next_state=to

def add_dog(name,dtype):
    if not any(d["name"]==name for d in dogs):
        dogs.append({"name":name,"x":px-90,"type":dtype})

def update_dogs():
    for i,d in enumerate(dogs):
        tx=px-90-i*75
        d["x"]+=(tx-d["x"])*0.1

def draw_dogs(surface):
    for d in dogs:
        if d["type"]=="shepherd": draw_shepherd(surface,d["x"],GROUND_Y-64,d["name"])
        else: draw_moshi(surface,d["x"],GROUND_Y-64,d["name"])

def init_skels():
    global skels,skel_hp
    skels=[{"x":500.0,"alive":True,"id":0},{"x":700.0,"alive":True,"id":1},{"x":950.0,"alive":True,"id":2}]
    skel_hp={0:3,1:3,2:3}

def init_boss_vars():
    global boss_hp,boss_alive,crate_drop,crate_hit,boss_x,boss_y,spell_timer,spell_on,ltng_timer
    boss_hp=10; boss_alive=True; crate_drop=False; crate_hit=False
    boss_x=900.0; boss_y=float(GROUND_Y-104); spell_timer=0; spell_on=False; ltng_timer=0

running=True
while running:
    clock.tick(60)
    tick+=1

    for event in pygame.event.get():
        if event.type==pygame.QUIT: pygame.quit(); sys.exit()
        if event.type==pygame.KEYDOWN:
            if event.key==pygame.K_ESCAPE: pygame.quit(); sys.exit()
            if event.key==pygame.K_RETURN and state==S_TITLE:
                state=S_GRASS; reset_player()
                show_dlg("Use WASD to move! Walk right and find the sword!", 300)

        if event.type==pygame.MOUSEBUTTONDOWN and event.button==1:
            # Dismiss click-to-dismiss dialogue first
            if dlg_active and dlg_click_dismiss:
                dlg_active=False
                dlg_click_dismiss=False
            elif state==S_GRASS and has_sword and not p_dead:
                hit_timer=15
                show_dlg("Nice swing! Now follow the arrow into the Dark Forest!", 250)

            if state==S_DUNGEON and has_sword and not p_dead:
                hit_timer=15
                for sk in skels:
                    if sk["alive"] and abs(px-sk["x"])<90:
                        skel_hp[sk["id"]]-=1
                        if skel_hp[sk["id"]]<=0: sk["alive"]=False

            if state==S_BOSS and has_sword and not p_dead:
                hit_timer=15
                if boss_alive and not crate_drop and abs(px-boss_x)<130:
                    boss_hp-=1
                    if boss_hp<=0:
                        boss_alive=False; crate_drop=True
                        show_dlg("The wizard falls! A crate appeared — click it!", 300)
                if crate_drop and not crate_hit:
                    cx,cy=int(boss_x),int(boss_y)+80
                    if cx<=event.pos[0]<=cx+40 and cy<=event.pos[1]<=cy+40:
                        crate_hit=True; start_trans(S_LETTER)

            if state==S_LETTER:
                btn=pygame.Rect(SCREEN_WIDTH//2-100,SCREEN_HEIGHT-90,200,38)
                if btn.collidepoint(event.pos): start_trans(S_ENDING)

            if state==S_ENDING:
                btn=pygame.Rect(SCREEN_WIDTH//2-80,SCREEN_HEIGHT-70,160,40)
                if btn.collidepoint(event.pos): pygame.quit(); sys.exit()

    if not trans:
        keys=pygame.key.get_pressed()

        if not p_dead:
            if keys[pygame.K_a]: px-=5; facing_r=False
            if keys[pygame.K_d]: px+=5; facing_r=True
            if keys[pygame.K_w] and on_ground: pvy=-16; on_ground=False
            px=max(0,min(px,SCREEN_WIDTH-5))

        if not on_ground:
            pvy+=0.8; py+=pvy
            if py>=GROUND_Y-54: py=GROUND_Y-54; pvy=0; on_ground=True

        if dlg_active:
            if not dlg_click_dismiss:
                dlg_timer-=1
                if dlg_timer<=0: dlg_active=False

        if hit_timer>0: hit_timer-=1
        if player_hit_flash>0: player_hit_flash-=1

        if p_dead:
            dead_timer-=1
            if dead_timer<=0:
                p_dead=False; player_hp=player_maxhp
                px=100.0; py=float(GROUND_Y-54)

        update_dogs()

        # GRASSLANDS
        if state==S_GRASS:
            if not has_sword and abs(px-sword_x)<50:
                has_sword=True
                show_dlg("You got the sword! Use your power with courage and strength! Click to swing!", 300)
                arrow_on=True
            if px>=SCREEN_WIDTH-40 and has_sword:
                start_trans(S_FOREST)

        # FOREST
        elif state==S_FOREST:
            if not any(d["name"]=="Skye" for d in dogs):
                add_dog("Skye","shepherd")
                show_dlg("Oh hey mommy! It's me Skye! Let's go! Keep walking right!", 9999, click_to_dismiss=True)
            if px>=SCREEN_WIDTH-40 and not dlg_active: start_trans(S_DESERT)

        # DESERT
        elif state==S_DESERT:
            if not any(d["name"]=="Atari" for d in dogs):
                add_dog("Atari","shepherd")
                show_dlg("Mommy! There is no water here! It's me Atari! Keep going!", 9999, click_to_dismiss=True)
            if px>=SCREEN_WIDTH-40 and not dlg_active: start_trans(S_JUNGLE)

        # JUNGLE
        elif state==S_JUNGLE:
            if not any(d["name"]=="Moshi" for d in dogs):
                add_dog("Moshi","moshi")
                show_dlg("Mommy I want food! It's me Moshi! All dogs together now!", 9999, click_to_dismiss=True)
            if px>=SCREEN_WIDTH-40 and not dlg_active: start_trans(S_DUNGEON)

        # DUNGEON
        elif state==S_DUNGEON:
            all_dead=all(not s["alive"] for s in skels)
            if all_dead and not trans: start_trans(S_BOSS)
            for sk in skels:
                if sk["alive"]:
                    dx=px-sk["x"]
                    sk["x"]+=1.5*(1 if dx>0 else -1)
                    if abs(dx)<40 and not p_dead and tick%90==0:
                        player_hp-=1
                        player_hit_flash=20  # red flash!
                        if player_hp<=0:
                            p_dead=True; dead_timer=180; player_hp=0
                            show_dlg("Really bruh? You died! Come on I showed you how to use the sword baby!", 300, click_to_dismiss=True)

        # BOSS
        elif state==S_BOSS:
            if boss_alive and not crate_drop:
                spell_timer+=1
                if spell_timer%180==0: spell_on=True; ltng_timer=30
                if ltng_timer>0:
                    ltng_timer-=1
                    spell_x=int(boss_x+40); spell_y=int(boss_y)
                    if ltng_timer==20 and not p_dead:
                        player_hp-=2
                        player_hit_flash=20
                        if player_hp<=0:
                            p_dead=True; dead_timer=180; player_hp=0
                            show_dlg("You didn't even hit him! Get up and fight!", 300, click_to_dismiss=True)
                else: spell_on=False

        # ENDING
        elif state==S_ENDING:
            if tick%10==0: hearts.append([random.randint(0,SCREEN_WIDTH),-20,random.uniform(1.5,3)])
            for h in hearts: h[1]+=h[2]
            hearts=[h for h in hearts if h[1]<SCREEN_HEIGHT+30]

    # Transition
    if trans:
        t_alpha+=8*t_dir
        if t_dir==1 and t_alpha>=255:
            t_alpha=255; t_dir=-1
            state=next_state; reset_player(); arrow_on=False; dlg_active=False
            if state==S_FOREST:
                show_dlg("You enter the Dark Forest... something moves in the shadows!", 280)
            elif state==S_DESERT:
                show_dlg("A vast desert stretches before you... the heat is intense!", 280)
            elif state==S_JUNGLE:
                show_dlg("The jungle is thick with vines and strange sounds...", 280)
            elif state==S_DUNGEON:
                init_skels()
                show_dlg("A dark dungeon... skeletons ahead! Click to swing your sword!", 300)
            elif state==S_BOSS:
                init_boss_vars()
                show_dlg("HAHAHAHAHA! I got you now! I am Daniel the Dark Wizard!", 300)
            elif state==S_ENDING:
                hearts=[]
        elif t_dir==-1 and t_alpha<=0:
            t_alpha=0; trans=False

    # Draw
    screen.fill(DARK_BLUE)

    if state==S_TITLE:
        screen.fill((10,10,30))
        for i in range(60):
            pygame.draw.circle(screen,WHITE,((i*137+50)%SCREEN_WIDTH,(i*89+30)%(SCREEN_HEIGHT//2)),1)
        t=font_title.render("The Chloe Game",True,GOLD)
        screen.blit(t,(SCREEN_WIDTH//2-t.get_width()//2,230))
        s=font_med.render("Press ENTER to begin",True,WHITE)
        screen.blit(s,(SCREEN_WIDTH//2-s.get_width()//2,320))
        m=font_small.render("Made with love by Daniel",True,PINK)
        screen.blit(m,(SCREEN_WIDTH//2-m.get_width()//2,SCREEN_HEIGHT-60))

    elif state==S_GRASS:
        draw_bg(screen,bg_grass,(135,206,235))
        draw_ground(screen)
        if not has_sword: draw_sword_pickup(screen,sword_x,sword_y,tick)
        draw_dogs(screen)
        if hit_timer>0: draw_hit(screen,int(px+40),int(py+25))
        draw_player(screen,px,py,facing_r,has_sword)
        if player_hit_flash>0:
            flash=pygame.Surface((30,54),pygame.SRCALPHA)
            flash.fill((255,0,0,120))
            screen.blit(flash,(int(px),int(py)))
        if arrow_on: draw_arrow(screen,SCREEN_WIDTH-60,GROUND_Y-80,tick)
        draw_hp(screen,player_hp,player_maxhp)
        if dlg_active: draw_dialogue(screen,dlg_text,dlg_click_dismiss)

    elif state==S_FOREST:
        draw_bg(screen,bg_forest,(20,40,20))
        draw_ground(screen,(20,80,20),(30,50,10))
        draw_dogs(screen)
        draw_player(screen,px,py,facing_r,has_sword)
        if player_hit_flash>0:
            flash=pygame.Surface((30,54),pygame.SRCALPHA)
            flash.fill((255,0,0,120))
            screen.blit(flash,(int(px),int(py)))
        draw_arrow(screen,SCREEN_WIDTH-60,GROUND_Y-80,tick)
        draw_hp(screen,player_hp,player_maxhp)
        if dlg_active: draw_dialogue(screen,dlg_text,dlg_click_dismiss)

    elif state==S_DESERT:
        draw_bg(screen,bg_desert,(210,180,100))
        draw_ground(screen,(210,180,100),(180,150,80))
        draw_dogs(screen)
        draw_player(screen,px,py,facing_r,has_sword)
        if player_hit_flash>0:
            flash=pygame.Surface((30,54),pygame.SRCALPHA)
            flash.fill((255,0,0,120))
            screen.blit(flash,(int(px),int(py)))
        draw_arrow(screen,SCREEN_WIDTH-60,GROUND_Y-80,tick)
        draw_hp(screen,player_hp,player_maxhp)
        if dlg_active: draw_dialogue(screen,dlg_text,dlg_click_dismiss)

    elif state==S_JUNGLE:
        draw_bg(screen,bg_jungle,(0,80,20))
        draw_ground(screen,(0,120,30),(20,80,10))
        draw_dogs(screen)
        draw_player(screen,px,py,facing_r,has_sword)
        if player_hit_flash>0:
            flash=pygame.Surface((30,54),pygame.SRCALPHA)
            flash.fill((255,0,0,120))
            screen.blit(flash,(int(px),int(py)))
        draw_arrow(screen,SCREEN_WIDTH-60,GROUND_Y-80,tick)
        draw_hp(screen,player_hp,player_maxhp)
        if dlg_active: draw_dialogue(screen,dlg_text,dlg_click_dismiss)

    elif state==S_DUNGEON:
        draw_bg(screen,bg_dungeon,(20,10,30))
        draw_ground(screen,(60,40,80),(40,20,60))
        for sk in skels:
            if sk["alive"]:
                draw_skeleton(screen,sk["x"],GROUND_Y-64)
                bw=40
                pygame.draw.rect(screen,RED,(int(sk["x"])+10,GROUND_Y-74,bw,6))
                pygame.draw.rect(screen,GREEN,(int(sk["x"])+10,GROUND_Y-74,int(bw*skel_hp[sk["id"]]/3),6))
        draw_dogs(screen)
        if hit_timer>0: draw_hit(screen,int(px+40),int(py+25))
        draw_player(screen,px,py,facing_r,has_sword)
        if player_hit_flash>0:
            flash=pygame.Surface((30,54),pygame.SRCALPHA)
            flash.fill((255,0,0,150))
            screen.blit(flash,(int(px),int(py)))
            # Big red X mark above player head
            pygame.draw.line(screen,RED,(int(px)+5,int(py)-25),(int(px)+25,int(py)-5),4)
            pygame.draw.line(screen,RED,(int(px)+25,int(py)-25),(int(px)+5,int(py)-5),4)
        draw_hp(screen,player_hp,player_maxhp)
        if dlg_active: draw_dialogue(screen,dlg_text,dlg_click_dismiss)

    elif state==S_BOSS:
        draw_bg(screen,bg_dungeon,(10,5,20))
        draw_ground(screen,(40,20,60),(20,10,40))
        if boss_alive: draw_wizard(screen,int(boss_x),int(boss_y),boss_hp)
        if crate_drop and not crate_hit:
            draw_crate(screen,int(boss_x),int(boss_y)+80)
            screen.blit(font_small.render("Click the crate!",True,GOLD),(int(boss_x)-5,int(boss_y)+125))
        if spell_on and ltng_timer>0:
            draw_lightning(screen,spell_x,spell_y,int(px+15),int(py))
        draw_dogs(screen)
        if hit_timer>0: draw_hit(screen,int(px+40),int(py+25))
        draw_player(screen,px,py,facing_r,has_sword)
        if player_hit_flash>0:
            flash=pygame.Surface((30,54),pygame.SRCALPHA)
            flash.fill((255,0,0,150))
            screen.blit(flash,(int(px),int(py)))
            pygame.draw.line(screen,RED,(int(px)+5,int(py)-25),(int(px)+25,int(py)-5),4)
            pygame.draw.line(screen,RED,(int(px)+25,int(py)-25),(int(px)+5,int(py)-5),4)
        draw_hp(screen,player_hp,player_maxhp)
        if dlg_active: draw_dialogue(screen,dlg_text,dlg_click_dismiss)

    elif state==S_LETTER:
        screen.fill((20,10,40))
        p=pygame.Rect(100,40,SCREEN_WIDTH-200,SCREEN_HEIGHT-120)
        pygame.draw.rect(screen,(245,235,200),p,border_radius=10)
        pygame.draw.rect(screen,BROWN,p,3,border_radius=10)
        for i,line in enumerate(letter_lines):
            c=BROWN if i==0 else (60,40,20)
            f=font_med if i==0 else font_small
            screen.blit(f.render(line,True,c),(p.x+40,p.y+25+i*30))
        btn=pygame.Rect(SCREEN_WIDTH//2-100,SCREEN_HEIGHT-85,200,38)
        pygame.draw.rect(screen,GOLD,btn,border_radius=8)
        pygame.draw.rect(screen,BROWN,btn,2,border_radius=8)
        bt=font_med.render("Done reading <3",True,BROWN)
        screen.blit(bt,(btn.x+btn.w//2-bt.get_width()//2,btn.y+9))

    elif state==S_ENDING:
        screen.fill((10,5,30))
        for i in range(80):
            pygame.draw.circle(screen,WHITE,((i*137+50)%SCREEN_WIDTH,(i*89+30)%SCREEN_HEIGHT),1)
        bob=int(math.sin(tick*0.1)*10)
        draw_player(screen,SCREEN_WIDTH//2-100,GROUND_Y-100+bob,True,True)
        draw_shepherd(screen,SCREEN_WIDTH//2-230,GROUND_Y-80+int(math.sin(tick*0.1+1)*8),"Skye")
        draw_shepherd(screen,SCREEN_WIDTH//2+80, GROUND_Y-80+int(math.sin(tick*0.1+2)*8),"Atari")
        draw_moshi(screen,  SCREEN_WIDTH//2+160,GROUND_Y-70+int(math.sin(tick*0.1+3)*8),"Moshi")
        pygame.draw.rect(screen,(40,30,80),(0,GROUND_Y,SCREEN_WIDTH,SCREEN_HEIGHT-GROUND_Y))
        draw_hearts(screen,hearts)
        et=font_title.render("The End",True,GOLD)
        screen.blit(et,(SCREEN_WIDTH//2-et.get_width()//2,80))
        lt=font_med.render("I love you Chloe <3",True,PINK)
        screen.blit(lt,(SCREEN_WIDTH//2-lt.get_width()//2,160))
        btn=pygame.Rect(SCREEN_WIDTH//2-80,SCREEN_HEIGHT-70,160,40)
        pygame.draw.rect(screen,GOLD,btn,border_radius=8)
        pygame.draw.rect(screen,BROWN,btn,2,border_radius=8)
        bte=font_med.render("Exit Game",True,BROWN)
        screen.blit(bte,(btn.x+btn.w//2-bte.get_width()//2,btn.y+10))

    if trans and t_alpha>0:
        ov=pygame.Surface((SCREEN_WIDTH,SCREEN_HEIGHT))
        ov.fill(BLACK); ov.set_alpha(t_alpha)
        screen.blit(ov,(0,0))

    pygame.display.flip()

pygame.quit()
sys.exit()