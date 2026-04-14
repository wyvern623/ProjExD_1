import os
import sys
import pygame as pg

os.chdir(os.path.dirname(os.path.abspath(__file__)))


def main():
    pg.display.set_caption("はばたけ！こうかとん")
    screen = pg.display.set_mode((800, 600))
    clock  = pg.time.Clock()
    bg_img = pg.image.load("fig/pg_bg.jpg")
    bg_img2 = pg.transform.flip(bg_img, True, False)  # 左右反転
    tmr = 0
    kk_img = pg.image.load("fig/3.png")
    kk_img = pg.transform.flip(kk_img, True, False)  # 左右反転
    kk_rct = kk_img.get_rect()       # 画像のRectを取得
    kk_rct.center = (300, 200)        # 初期座標
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT: return

        x = tmr % 3200
        screen.blit(bg_img, [-x, 0])
        screen.blit(bg_img2, [-x + 1600, 0]) # 反転したものを配置
        screen.blit(bg_img, [-x + 3200, 0])
        key_lst = pg.key.get_pressed()
        
        # 背景と同じ速度で左に流す
        move_x = -1
        move_y = 0

        # キー入力に応じてこうかとんを移動させる
        if key_lst[pg.K_UP]:
            move_y -= 1
        if key_lst[pg.K_DOWN]:
            move_y += 1
        if key_lst[pg.K_LEFT]:
            move_x -= 1
        if key_lst[pg.K_RIGHT]:
            move_x += 2
        kk_rct.move_ip(move_x, move_y)
        screen.blit(kk_img, kk_rct)

        pg.display.update()
        tmr += 1        
        
        # fpsを200に変更
        clock.tick(200)


if __name__ == "__main__":
    pg.init()
    main()
    pg.quit()
    sys.exit()
