from PIL import Image, ImageDraw
import os

os.makedirs('assets/icons', exist_ok=True)
sizes = [48, 72, 96, 144, 192, 512]

for size in sizes:
    im = Image.new('RGBA', (size, size), (17, 24, 39, 255))
    d = ImageDraw.Draw(im)

    # Rounded crimson/red POS card
    m = size * 0.08
    d.rounded_rectangle((m, m, size - m, size - m), radius=size * 0.22, fill=(220, 38, 38, 255))

    # Inner dark/white storefront receipt badge
    rx0, ry0, rx1, ry1 = size * 0.23, size * 0.20, size * 0.77, size * 0.78
    d.rounded_rectangle((rx0, ry0, rx1, ry1), radius=size * 0.08, fill=(255, 255, 255, 255))

    # Amber top header bar
    d.rounded_rectangle(
        (rx0 + size * 0.05, ry0 + size * 0.06, rx1 - size * 0.05, ry0 + size * 0.22),
        radius=size * 0.04,
        fill=(245, 158, 11, 255),
    )

    # Receipt lines
    lw = max(2, int(size * 0.036))
    for i, frac in enumerate([0.36, 0.50, 0.64]):
        y = size * frac
        x1 = rx1 - (size * 0.18 if i == 2 else size * 0.10)
        d.line((rx0 + size * 0.10, y, x1, y), fill=(15, 23, 42, 255), width=lw)

    # Bluetooth / thermal print badge bottom-right
    br = size * 0.135
    bx, by = size * 0.75, size * 0.75
    d.ellipse(
        (bx - br, by - br, bx + br, by + br),
        fill=(37, 99, 235, 255),
        outline=(255, 255, 255, 255),
        width=max(1, int(size * 0.022)),
    )
    sw = max(1, int(size * 0.025))
    d.line((bx - br * 0.20, by - br * 0.52, bx - br * 0.20, by + br * 0.52), fill=(255, 255, 255, 255), width=sw)
    d.line((bx - br * 0.20, by - br * 0.52, bx + br * 0.35, by - br * 0.15), fill=(255, 255, 255, 255), width=sw)
    d.line((bx + br * 0.35, by - br * 0.15, bx - br * 0.35, by + br * 0.32), fill=(255, 255, 255, 255), width=sw)
    d.line((bx - br * 0.20, by, bx + br * 0.35, by + br * 0.25), fill=(255, 255, 255, 255), width=sw)
    d.line((bx + br * 0.35, by + br * 0.25, bx - br * 0.20, by + br * 0.52), fill=(255, 255, 255, 255), width=sw)
    d.line((bx - br * 0.20, by, bx - br * 0.56, by - br * 0.28), fill=(255, 255, 255, 255), width=sw)
    d.line((bx - br * 0.20, by, bx - br * 0.56, by + br * 0.28), fill=(255, 255, 255, 255), width=sw)

    im.save(f'assets/icons/minimart-{size}.png')
