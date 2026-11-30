"""Personagem modular do jogador: camadas separadas (corpo, cabelo, roupa) para três moldes:
  walk 64x96 (4 colunas x 4 direções, frame 16x24) | run 80x24 (5 frames) | face 192x48 (4 emoções).
As camadas usam cores-família para recolorir em tempo de execução (CharacterComposer):
  vermelho puro (r,0,0)  = pele   (valor = sombreamento)
  verde puro   (0,g,0)   = cabelo (valor = sombreamento)
Roupas usam cores finais. O contorno é refeito na composição (união das camadas).
Catálogo: data/character_parts.json (gerado aqui). Para ADICIONAR opções: desenhe a função, registre em
HAIRS/OUTFITS e rode tools/generate_assets.py (ou apenas solte PNGs + entrada no JSON)."""
import json
import os
from PIL import Image
from common import Cv, hx, shade, save, ROOT

EYE = hx("#2f3f5a")
WHITE = hx("#ffffff")
MOUTH = hx("#a8473f")
MOUTH_F = hx("#c75a6a")


def SK(f=1.0): return (round(255 * f), 0, 0, 255)
def HR(f=1.0): return (0, round(255 * f), 0, 255)


GENDERS = [("masculino", "Masculino", "masc"), ("feminino", "Feminino", "fem"), ("neutro", "Neutro", "masc")]
SKINS = [("palido", "Pálida", "#f6d9bd"), ("clara", "Clara", "#e3b48b"), ("parda", "Parda", "#c58f66"),
         ("morena", "Morena", "#8d5a3c"), ("escura", "Escura", "#5b3a29")]
HAIR_COLORS = [("preto", "Preto", "#1e1a22"), ("castanho", "Castanho", "#5a3a28"), ("loiro", "Loiro", "#e8c75a"),
               ("ruivo", "Ruivo", "#b5533c"), ("cinza", "Cinza", "#9aa3b5"), ("azul", "Azul", "#3b82d6"),
               ("rosa", "Rosa", "#ee7fb0")]
HAIRS = [("curto", "Curto", "short"), ("raspado", "Raspado", "buzz"), ("chanel", "Chanel", "chanel"),
         ("longo", "Longo", "long"), ("cacheado", "Cacheado", "wavy"), ("coque", "Coque", "bun"),
         ("rabo", "Rabo de cavalo", "ponytail")]
# roupa: torso, mangas(long|short), calça(long|short), calça cor, tênis, jaqueta aberta (cor interna), detalhes
OUTFITS = {
    "farda": dict(name="Farda do IFRN", torso="#f2f2f5", trim="#2f8a4a", sleeves="short", pants_len="long", pants="#3a4a6a", shoes="#22222c", inner=None, details=["collar", "stripe"]),
    "moletom": dict(name="Moletom", torso="#6f7f9a", trim="#55647e", sleeves="long", pants_len="long", pants="#2d3447", shoes="#f2f2f5", inner=None, details=["pocket"]),
    "camiseta": dict(name="Camiseta e bermuda", torso="#f4d04d", trim="#d9a21f", sleeves="short", pants_len="short", pants="#3b82d6", shoes="#d9453b", inner=None, details=[]),
    "jaqueta_azul": dict(name="Jaqueta azul", torso="#3b82d6", trim="#2f5fb0", sleeves="long", pants_len="long", pants="#3a4256", shoes="#f2f2f5", inner="#e8edf5", details=[]),
    "jaqueta_verde": dict(name="Jaqueta verde", torso="#4f9e5a", trim="#2f7a43", sleeves="long", pants_len="long", pants="#4a5568", shoes="#e0c040", inner="#9aa3ad", details=[]),
}


def R(c, x0, y0, x1, y1, col):
    c.rect(x0, y0, x1, y1, col)


def swing(step):
    return {1: (-1, 1), 2: (1, -1)}.get(step, (0, 0))


def ends(step):
    return (20 if step == 1 else 21, 20 if step == 2 else 21)


# =================================================================== WALK
def body_front(c, step, gender):
    sw = swing(step); a_end, b_end = ends(step)
    R(c, 5, 18, 7, a_end, SK(0.95)); R(c, 8, 18, 10, b_end, SK(0.95))
    R(c, 3, 10 + sw[0], 3, 16 + sw[0], SK()); R(c, 12, 10 + sw[1], 12, 16 + sw[1], SK())
    R(c, 6, 9, 9, 10, SK(0.82))
    R(c, 4, 3, 11, 9, SK()); R(c, 4, 9, 11, 9, SK(0.82))
    c.pt(6, 7, EYE); c.pt(9, 7, EYE)
    c.pt(7, 9, MOUTH_F if gender == "feminino" else MOUTH); c.pt(8, 9, MOUTH_F if gender == "feminino" else MOUTH)
    if gender == "feminino":
        c.pt(5, 6, EYE); c.pt(10, 6, EYE)


def body_back(c, step, gender):
    sw = swing(step); a_end, b_end = ends(step)
    R(c, 5, 18, 7, a_end, SK(0.95)); R(c, 8, 18, 10, b_end, SK(0.95))
    R(c, 3, 10 + sw[0], 3, 16 + sw[0], SK()); R(c, 12, 10 + sw[1], 12, 16 + sw[1], SK())
    R(c, 4, 3, 11, 9, SK()); R(c, 6, 9, 9, 10, SK(0.82))


def body_side(c, step, gender):
    f_end = 20 if step == 1 else 21; b_end = 20 if step == 2 else 21
    arm = {1: 1, 2: -1}.get(step, 0)
    R(c, 5, 18, 7, b_end, SK(0.8)); R(c, 7, 18, 9, f_end, SK(0.95))
    R(c, 6 + arm, 10, 8 + arm, 16, SK(0.9))
    R(c, 4, 3, 10, 9, SK()); R(c, 4, 9, 10, 9, SK(0.82))
    c.pt(5, 7, EYE); c.pt(4, 8, SK(0.88)); c.pt(5, 9, MOUTH_F if gender == "feminino" else MOUTH)
    if gender == "feminino":
        c.pt(5, 6, EYE); c.pt(4, 7, EYE)


def outfit_front(c, step, o, fem):
    sw = swing(step); a_end, b_end = ends(step)
    tc, tr = hx(o["torso"]), hx(o["trim"])
    R(c, 4, 10, 11, 17, tc)
    if fem:
        for (x, y) in ((4, 16), (4, 17), (11, 16), (11, 17), (4, 15), (11, 15)):
            c.pt(x, y, (0, 0, 0, 0))
        R(c, 5, 15, 10, 16, shade(tc, 0.92))
    sl_end = 15 if o["sleeves"] == "long" else 12
    R(c, 3, 10 + sw[0], 3, sl_end + sw[0], tc); R(c, 12, 10 + sw[1], 12, sl_end + sw[1], tc)
    if o["inner"]:
        R(c, 6, 10, 9, 17, hx(o["inner"])); c.pt(5, 12, hx("#f2c94c")); c.pt(10, 14, hx("#4d8fe0"))
    if "collar" in o["details"]:
        R(c, 5, 10, 10, 10, tr); c.pt(7, 11, tr); c.pt(8, 11, tr)
    if "stripe" in o["details"]:
        R(c, 3, 10 + sw[0], 3, 10 + sw[0], tr); R(c, 12, 10 + sw[1], 12, 10 + sw[1], tr)
    if "pocket" in o["details"]:
        R(c, 5, 14, 10, 15, tr); c.pt(5, 14, shade(tc, 0.8)); c.pt(10, 14, shade(tc, 0.8))
    pl = 19 if o["pants_len"] == "short" else None
    pa = min(a_end, pl) if pl else a_end; pb = min(b_end, pl) if pl else b_end
    R(c, 5, 18, 7, pa, hx(o["pants"])); R(c, 8, 18, 10, pb, hx(o["pants"]))
    R(c, 5, a_end + 1, 7, a_end + 1, hx(o["shoes"])); R(c, 8, b_end + 1, 10, b_end + 1, hx(o["shoes"]))


def outfit_back(c, step, o, fem):
    sw = swing(step); a_end, b_end = ends(step)
    tc = hx(o["torso"]); tr = hx(o["trim"])
    R(c, 4, 10, 11, 17, tc)
    if fem:
        for (x, y) in ((4, 16), (4, 17), (11, 16), (11, 17), (4, 15), (11, 15)):
            c.pt(x, y, (0, 0, 0, 0))
    sl_end = 15 if o["sleeves"] == "long" else 12
    R(c, 3, 10 + sw[0], 3, sl_end + sw[0], tc); R(c, 12, 10 + sw[1], 12, sl_end + sw[1], tc)
    if "stripe" in o["details"]:
        R(c, 5, 12, 10, 12, tr)
    if "pocket" in o["details"]:
        R(c, 6, 11, 9, 12, tr)  # capuz
    pl = 19 if o["pants_len"] == "short" else None
    pa = min(a_end, pl) if pl else a_end; pb = min(b_end, pl) if pl else b_end
    R(c, 5, 18, 7, pa, hx(o["pants"])); R(c, 8, 18, 10, pb, hx(o["pants"]))
    R(c, 5, a_end + 1, 7, a_end + 1, hx(o["shoes"])); R(c, 8, b_end + 1, 10, b_end + 1, hx(o["shoes"]))


def outfit_side(c, step, o, fem):
    f_end = 20 if step == 1 else 21; b_end = 20 if step == 2 else 21
    arm = {1: 1, 2: -1}.get(step, 0)
    tc = hx(o["torso"]); tr = hx(o["trim"])
    R(c, 5, 10, 10, 17, tc)
    if fem:
        c.pt(10, 16, (0, 0, 0, 0)); c.pt(10, 17, (0, 0, 0, 0))
    if o["inner"]:
        R(c, 5, 10, 5, 17, hx(o["inner"]))
    if "collar" in o["details"]:
        R(c, 5, 10, 6, 10, tr)
    if "pocket" in o["details"]:
        R(c, 5, 14, 7, 15, tr)
    if "stripe" in o["details"]:
        R(c, 5, 13, 10, 13, tr)
    pl = 19 if o["pants_len"] == "short" else None
    pb = min(b_end, pl) if pl else b_end; pf = min(f_end, pl) if pl else f_end
    R(c, 5, 18, 7, pb, shade(hx(o["pants"]), 0.85)); R(c, 7, 18, 9, pf, hx(o["pants"]))
    R(c, 5, b_end + 1, 7, b_end + 1, shade(hx(o["shoes"]), 0.85)); R(c, 6, f_end + 1, 9, f_end + 1, hx(o["shoes"]))
    sl_end = 15 if o["sleeves"] == "long" else 12
    R(c, 6 + arm, 10, 8 + arm, sl_end, shade(tc, 0.9))


def hair_front(c, st):
    h, hd = HR(), HR(0.8)
    if st == "short":
        R(c, 4, 2, 11, 4, h); c.pt(4, 5, h); c.pt(11, 5, h)
    elif st == "buzz":
        R(c, 4, 3, 11, 3, hd); c.pt(4, 4, hd); c.pt(11, 4, hd)
    elif st == "chanel":
        R(c, 3, 2, 12, 5, h); R(c, 3, 6, 4, 11, h); R(c, 11, 6, 12, 11, h); R(c, 5, 4, 10, 4, h)
    elif st == "long":
        R(c, 3, 2, 12, 5, h); R(c, 3, 6, 4, 15, h); R(c, 11, 6, 12, 15, h); R(c, 5, 4, 10, 4, h)
    elif st == "wavy":
        R(c, 4, 2, 11, 4, h); R(c, 3, 3, 3, 6, h); R(c, 12, 3, 12, 6, h)
        for p in ((4, 5), (11, 5), (5, 5), (10, 5), (7, 4), (4, 7), (11, 7)):
            c.pt(*p, h)
    elif st == "bun":
        R(c, 4, 2, 11, 4, h); R(c, 6, 0, 9, 1, h); c.pt(4, 5, h); c.pt(11, 5, h)
    elif st == "ponytail":
        R(c, 4, 2, 11, 4, h); c.pt(4, 5, h); c.pt(11, 5, h); R(c, 12, 5, 12, 9, h)


def hair_back(c, st):
    h, hd = HR(), HR(0.8)
    if st == "short":
        R(c, 4, 2, 11, 7, h)
    elif st == "buzz":
        R(c, 4, 3, 11, 6, hd)
    elif st == "chanel":
        R(c, 3, 2, 12, 11, h)
    elif st == "long":
        R(c, 3, 2, 12, 15, h)
    elif st == "wavy":
        R(c, 3, 2, 12, 8, h); c.pt(3, 8, (0, 0, 0, 0)); c.pt(12, 8, (0, 0, 0, 0)); c.pt(7, 9, h); c.pt(9, 9, h)
    elif st == "bun":
        R(c, 4, 2, 11, 8, h); R(c, 6, 0, 9, 1, h)
    elif st == "ponytail":
        R(c, 4, 2, 11, 7, h); R(c, 7, 7, 8, 14, h)


def hair_side(c, st, dx=0):
    h, hd = HR(), HR(0.8)
    def r(x0, y0, x1, y1, col=h): R(c, x0 + dx, y0, x1 + dx, y1, col)
    if st == "short":
        r(4, 2, 10, 4); r(8, 5, 10, 8)
    elif st == "buzz":
        r(4, 3, 10, 3, hd); r(8, 4, 10, 5, hd)
    elif st == "chanel":
        r(4, 2, 11, 4); r(7, 5, 11, 11); c.pt(4 + dx, 5, h)
    elif st == "long":
        r(4, 2, 11, 4); r(7, 5, 11, 15); c.pt(4 + dx, 5, h)
    elif st == "wavy":
        r(4, 2, 11, 4); r(8, 5, 11, 8); c.pt(9 + dx, 9, h); c.pt(4 + dx, 5, h)
    elif st == "bun":
        r(4, 2, 10, 4); r(8, 5, 10, 7); r(8, 0, 11, 2)
    elif st == "ponytail":
        r(4, 2, 10, 4); r(8, 5, 10, 7); r(11, 5, 12, 12)


def breath(img):
    out = Image.new("RGBA", img.size, (0, 0, 0, 0))
    out.paste(img.crop((0, 18, img.width, img.height)), (0, 18))
    out.alpha_composite(img.crop((0, 0, img.width, 18)), (0, 1))
    return out


def walk_sheet(draw_front, draw_back, draw_side):
    sheet = Image.new("RGBA", (64, 96), (0, 0, 0, 0))
    for col in range(3):
        fr = []
        for fn in (draw_front, None, None, draw_back):
            pass
        down = Cv(16, 24); draw_front(down, col)
        up = Cv(16, 24); draw_back(up, col)
        left = Cv(16, 24); draw_side(left, col)
        right = left.img.transpose(Image.FLIP_LEFT_RIGHT)
        for row, im in enumerate((down.img, left.img, right, up.img)):
            sheet.paste(im, (col * 16, row * 24))
    for row in range(4):
        sheet.paste(breath(sheet.crop((0, row * 24, 16, row * 24 + 24))), (48, row * 24))
    return sheet


# =================================================================== RUN (frames voltados p/ direita; desenhados p/ esquerda)
PHASES = [
    dict(front=(3, 18, 5, 21), back=(10, 17, 12, 20), arm_f=(3, 11, 5, 13), arm_b=(10, 13, 12, 16)),
    dict(front=(6, 18, 8, 21), back=(7, 18, 9, 20), arm_f=(5, 12, 7, 15), arm_b=(8, 12, 10, 15)),
    dict(front=(10, 18, 12, 21), back=(3, 17, 5, 20), arm_f=(10, 11, 12, 13), arm_b=(3, 13, 5, 16)),
    dict(front=(6, 18, 8, 20), back=(7, 18, 9, 21), arm_f=(8, 12, 10, 15), arm_b=(5, 12, 7, 15)),
]


def run_body(c, k, gender):
    if k == 0:  # agachado
        R(c, 4, 13, 9, 18, SK()); c.pt(8, 16, EYE); R(c, 4, 18, 9, 18, SK(0.82))
        R(c, 2, 18, 4, 22, SK(0.9)); R(c, 7, 21, 9, 22, SK(0.95)); R(c, 9, 20, 14, 22, SK(0.95))
        return
    ph = PHASES[k - 1]
    R(c, *ph["back"], SK(0.8)); R(c, *ph["front"], SK(0.95))
    R(c, *ph["arm_b"], SK(0.8)); R(c, *ph["arm_f"], SK(0.9))
    R(c, 3, 3, 9, 9, SK()); R(c, 3, 9, 9, 9, SK(0.82)); c.pt(4, 7, EYE)
    if gender == "feminino":
        c.pt(4, 6, EYE)


def run_outfit(c, k, o, fem):
    tc = hx(o["torso"]); tr = hx(o["trim"])
    if k == 0:
        R(c, 6, 17, 12, 21, tc); R(c, 2, 18, 4, 20, tc if o["sleeves"] == "long" else (0, 0, 0, 0))
        R(c, 9, 20, 12, 22, hx(o["pants"])); R(c, 13, 20, 15, 22, hx(o["shoes"])); R(c, 7, 21, 9, 22, hx(o["pants"]))
        return
    ph = PHASES[k - 1]
    bx0, by0, bx1, by1 = ph["back"]; fx0, fy0, fx1, fy1 = ph["front"]
    short = o["pants_len"] == "short"
    def pants(rect_, shd):
        x0, y0, x1, y1 = rect_
        end = min(y1, 19) if short else y1
        R(c, x0, y0, x1, end, shade(hx(o["pants"]), shd))
        R(c, x0, y1 + 1, x1 + 1, y1 + 1, shade(hx(o["shoes"]), shd))
    pants(ph["back"], 0.85)
    ab = ph["arm_b"]; R(c, ab[0], ab[1], ab[2], ab[1] + (3 if o["sleeves"] == "long" else 1), shade(tc, 0.8))
    R(c, 5, 10, 10, 17, tc)
    if o["inner"]:
        R(c, 5, 10, 5, 17, hx(o["inner"]))
    if "collar" in o["details"]:
        R(c, 5, 10, 6, 10, tr)
    pants(ph["front"], 1.0)
    af = ph["arm_f"]; R(c, af[0], af[1], af[2], af[1] + (3 if o["sleeves"] == "long" else 1), shade(tc, 0.95))


def run_hair(c, k, st):
    if k == 0:
        h = HR()
        R(c, 4, 12, 9, 13, h if st != "buzz" else HR(0.8))
        if st in ("chanel", "long", "wavy"):
            R(c, 7, 13, 10, 16, h)
        if st == "bun":
            R(c, 5, 10, 8, 11, h)
        if st == "ponytail":
            R(c, 9, 13, 11, 17, h)
        return
    hair_side(c, st, dx=-1)


def run_sheet(part_fn):
    sheet = Image.new("RGBA", (80, 24), (0, 0, 0, 0))
    for k in range(5):
        c = Cv(16, 24); part_fn(c, k)
        sheet.paste(c.img.transpose(Image.FLIP_LEFT_RIGHT), (k * 16, 0))
    return sheet


# =================================================================== FACE (grade 24x24 -> 48x48, 4 emoções em colunas)
EMOS = ["neutro", "feliz", "bravo", "surpreso"]


def face_body(c, emo, gender):
    R(c, 10, 17, 13, 19, SK(0.82)); R(c, 6, 5, 17, 17, SK()); R(c, 7, 17, 16, 17, SK(0.82))
    brow = HR(0.8)
    for x in (8, 14):
        iris = 8 if x == 8 else None
        if emo == "feliz":
            c.pt(x, 11, EYE if x == 14 else (0, 0, 0, 0)); c.pt(x + 1, 11, EYE if x == 8 else (0, 0, 0, 0))
            R(c, x, 12, x + 1, 12, EYE)
            c.pt(x, 11, SK()); c.pt(x + 1, 11, SK())
            c.pt(x + (1 if x == 8 else 0), 11, EYE)
        elif emo == "surpreso":
            R(c, x, 10, x + 1, 12, WHITE); c.pt(x + (0 if x == 8 else 1), 11, EYE); c.pt(x + (0 if x == 8 else 1), 12, EYE)
        else:
            R(c, x, 11, x + 1, 12, WHITE); c.pt(x + (0 if x == 8 else 1), 11, EYE); c.pt(x + (0 if x == 8 else 1), 12, EYE)
    if gender == "feminino":
        c.pt(7, 10, EYE); c.pt(16, 10, EYE)
    if emo == "bravo":
        for p in ((8, 9), (9, 10), (15, 9), (14, 10)):
            c.pt(*p, brow)
    elif emo == "surpreso":
        R(c, 8, 8, 9, 8, brow); R(c, 14, 8, 15, 8, brow)
    else:
        R(c, 8, 9, 9, 9, brow); R(c, 14, 9, 15, 9, brow)
    m = MOUTH_F if gender == "feminino" else MOUTH
    if emo == "feliz":
        R(c, 10, 14, 13, 14, WHITE); c.pt(9, 14, m); c.pt(14, 14, m); R(c, 10, 15, 13, 15, m)
    elif emo == "bravo":
        R(c, 10, 15, 13, 15, m); c.pt(10, 16, m); c.pt(13, 16, m)
    elif emo == "surpreso":
        R(c, 11, 14, 12, 16, m)
    else:
        c.pt(10, 14, m); c.pt(13, 14, m); R(c, 11, 15, 12, 15, m)
    c.pt(11, 13, SK(0.9))


def face_outfit(c, o):
    tc = hx(o["torso"]); tr = hx(o["trim"])
    R(c, 3, 19, 20, 23, tc)
    if o["inner"]:
        R(c, 9, 19, 14, 23, hx(o["inner"]))
    if "collar" in o["details"]:
        R(c, 8, 19, 15, 20, tr)
    if "stripe" in o["details"]:
        R(c, 3, 19, 5, 19, tr); R(c, 18, 19, 20, 19, tr)
    if "pocket" in o["details"]:
        R(c, 8, 21, 15, 21, tr)


def face_hair(c, st):
    h, hd = HR(), HR(0.8)
    if st == "short":
        R(c, 5, 3, 18, 6, h); R(c, 5, 7, 6, 9, h); R(c, 17, 7, 18, 9, h)
    elif st == "buzz":
        R(c, 6, 4, 17, 5, hd); R(c, 6, 6, 6, 7, hd); R(c, 17, 6, 17, 7, hd)
    elif st == "chanel":
        R(c, 4, 3, 19, 6, h); R(c, 4, 7, 6, 19, h); R(c, 17, 7, 19, 19, h); R(c, 7, 6, 16, 7, h)
    elif st == "long":
        R(c, 4, 3, 19, 6, h); R(c, 4, 7, 6, 23, h); R(c, 17, 7, 19, 23, h); R(c, 7, 6, 16, 7, h)
    elif st == "wavy":
        R(c, 5, 3, 18, 6, h); R(c, 4, 5, 5, 10, h); R(c, 18, 5, 19, 10, h)
        for p in ((6, 7), (17, 7)):
            c.pt(*p, h)
    elif st == "bun":
        R(c, 5, 3, 18, 6, h); R(c, 5, 7, 6, 10, h); R(c, 17, 7, 18, 10, h); R(c, 9, 0, 14, 2, h)
    elif st == "ponytail":
        R(c, 5, 3, 18, 6, h); R(c, 5, 7, 6, 9, h); R(c, 17, 7, 18, 9, h); R(c, 19, 6, 21, 15, h)


def face_sheet(part_fn):
    sheet = Image.new("RGBA", (192, 48), (0, 0, 0, 0))
    for i, emo in enumerate(EMOS):
        c = Cv(24, 24); part_fn(c, emo)
        sheet.paste(c.img.resize((48, 48), Image.NEAREST), (i * 48, 0))
    return sheet


# =================================================================== geração
def build_all():
    out = lambda kind, name, im: save(im, f"assets/characters/parts/{kind}/{name}.png")
    for gid, _, shape in GENDERS:
        out("walk", f"body_{gid}", walk_sheet(lambda c, s, g=gid: body_front(c, s, g), lambda c, s, g=gid: body_back(c, s, g),
                                              lambda c, s, g=gid: body_side(c, s, g)))
        out("run", f"body_{gid}", run_sheet(lambda c, k, g=gid: run_body(c, k, g)))
        out("face", f"body_{gid}", face_sheet(lambda c, e, g=gid: face_body(c, e, g)))
    for hid, _, st in HAIRS:
        out("walk", f"hair_{hid}", walk_sheet(lambda c, s, st=st: hair_front(c, st), lambda c, s, st=st: hair_back(c, st),
                                              lambda c, s, st=st: hair_side(c, st)))
        out("run", f"hair_{hid}", run_sheet(lambda c, k, st=st: run_hair(c, k, st)))
        out("face", f"hair_{hid}", face_sheet(lambda c, e, st=st: face_hair(c, st)))
    for oid, o in OUTFITS.items():
        for shape in ("masc", "fem"):
            fem = shape == "fem"
            out("walk", f"outfit_{oid}_{shape}", walk_sheet(lambda c, s, o=o, f=fem: outfit_front(c, s, o, f), lambda c, s, o=o, f=fem: outfit_back(c, s, o, f),
                                                            lambda c, s, o=o, f=fem: outfit_side(c, s, o, f)))
            out("run", f"outfit_{oid}_{shape}", run_sheet(lambda c, k, o=o, f=fem: run_outfit(c, k, o, f)))
            out("face", f"outfit_{oid}_{shape}", face_sheet(lambda c, e, o=o: face_outfit(c, o)))
    catalog = {
        "_nota": "Catálogo de partes do personagem. Para adicionar uma opção: gere os PNGs em assets/characters/parts/{walk,run,face}/ e inclua a entrada aqui.",
        "frames": {"walk": [16, 24], "run": [16, 24], "face": [48, 48]},
        "genders": [{"id": g, "name": n, "shape": s} for g, n, s in GENDERS],
        "skins": [{"id": i, "name": n, "color": c} for i, n, c in SKINS],
        "hair_colors": [{"id": i, "name": n, "color": c} for i, n, c in HAIR_COLORS],
        "hairs": [{"id": i, "name": n} for i, n, _ in HAIRS],
        "outfits": [{"id": k, "name": v["name"]} for k, v in OUTFITS.items()],
        "defaults": {"gender": "neutro", "skin": "clara", "hair": "curto", "hair_color": "castanho", "outfit": "jaqueta_azul"},
    }
    with open(os.path.join(ROOT, "data/character_parts.json"), "w", encoding="utf-8") as f:
        json.dump(catalog, f, ensure_ascii=False, indent=2)
        f.write("\n")
    return catalog
