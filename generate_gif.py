from PIL import Image, ImageDraw, ImageFont
import math
import os

OUT = "d:/SMK/rose_day/rose_day.gif"
W, H = 600, 400
FRAMES = 40

def vertical_gradient(draw, w, h, top_color, bottom_color):
    for y in range(h):
        t = y / (h - 1)
        r = int(top_color[0] * (1 - t) + bottom_color[0] * t)
        g = int(top_color[1] * (1 - t) + bottom_color[1] * t)
        b = int(top_color[2] * (1 - t) + bottom_color[2] * t)
        draw.line([(0, y), (w, y)], fill=(r, g, b))

def make_frame(t_index):
    t = t_index / (FRAMES - 1)
    img = Image.new('RGBA', (W, H), (255, 255, 255, 0))
    draw = ImageDraw.Draw(img)
    # background gradient
    vertical_gradient(draw, W, H, (255, 230, 238), (255, 200, 220))

    # glow
    for i in range(6):
        alpha = int(30 * (1 - i/6))
        bbox = [W//2 - 220 + i*20, H//2 - 110 + i*10, W//2 + 220 - i*20, H//2 + 190 - i*10]
        draw.ellipse(bbox, fill=(255, 180, 200, alpha))

    # stem
    stem_h = int(120 * (0.6 + 0.4 * t))
    stem_x = W//2 + 36
    draw.rectangle([stem_x-6, H//2+30, stem_x+6, H//2+30+stem_h], fill=(58, 110, 56))

    # rose bloom (concentric petals)
    bloom_scale = 0.2 + 0.85 * (1 - math.cos(t * math.pi)) / 2
    cx, cy = W//2, H//2 - 10
    base_radius = int(28 + 60 * bloom_scale)
    petals = [ (255,90,100), (220,35,60), (240,110,120), (255,150,160) ]
    for i, col in enumerate(petals):
        r = base_radius + i*10
        bbox = [cx - r, cy - r, cx + r, cy + r]
        draw.ellipse(bbox, fill=col+(255,))

    # center
    center_r = int(base_radius * 0.6)
    draw.ellipse([cx-center_r, cy-center_r, cx+center_r, cy+center_r], fill=(255,220,224,255))

    # text fade-in
    font = ImageFont.load_default()
    title = "Happy Rose Day"
    sub = "For Soumik"
    alpha_t = int(255 * min(1, (t * 2)))
    # shadow
    draw.text((W//2-1, 32+1), title, font=font, fill=(0,0,0,60), anchor='mm')
    draw.text((W//2, 32), title, font=font, fill=(155,22,38,alpha_t), anchor='mm')
    draw.text((W//2, 58), sub, font=font, fill=(120,30,40,alpha_t), anchor='mm')

    return img

def main():
    frames = []
    for i in range(FRAMES):
        frames.append(make_frame(i))

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    frames[0].save(OUT, save_all=True, append_images=frames[1:], duration=60, loop=0)
    print("Saved GIF to", OUT)

if __name__ == '__main__':
    main()
