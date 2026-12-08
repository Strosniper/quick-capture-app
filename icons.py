from PIL import Image, ImageDraw
for n in (192, 512):
    im = Image.new('RGB', (n, n), '#0B1120'); d = ImageDraw.Draw(im); u = n / 100
    d.rounded_rectangle([38*u, 22*u, 62*u, 56*u], radius=12*u, fill='#FFFFFF')
    d.arc([29*u, 30*u, 71*u, 66*u], 0, 180, fill='#0B6BC4', width=int(5*u))
    d.rectangle([47.5*u, 64*u, 52.5*u, 75*u], fill='#0B6BC4')
    d.rounded_rectangle([37*u, 73*u, 63*u, 78*u], radius=2*u, fill='#C8102E')
    im.save(f'icon-{n}.png')
