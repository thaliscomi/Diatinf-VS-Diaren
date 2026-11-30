"""Etapa 1 — Personagens: sprite sheets 64x96 (4 colunas: parado, andar A, andar B, respiração;
4 linhas: baixo, esquerda, direita, cima), frame 16x24, origem nos pés. Facesets 48x48 com 4 emoções."""
from PIL import Image, ImageDraw
from common import hx, shade, outline, save, P, INK, Cv


def new_canvas(w, h):
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    return img, img.load(), ImageDraw.Draw(img)


def rect(d, x0, y0, x1, y1, c):
    d.rectangle([x0, y0, x1, y1], fill=c)


SPECS = {
    # KN — ficha DIACIN: loiro curto, olhos verdes, pele branca, casaco/camisa aberta sobre a farda, bottons
    "kn": dict(skin="#f6d9bd", hair="#e8c75a", hair_style="short", eyes="#3fae4f",
               outer="#4f9e5a", inner="#9aa3ad", pants="#4a5568", shoes="#e0c040",
               acc=["jacket_open", "buttons"]),
    # Maria — ficha DIACON: castanho crespo chanel, pele negra, olhos violeta, óculos, farda arrumada
    "maria": dict(skin="#7b4b34", hair="#4a2f22", hair_style="chanel", eyes="#8a5cd0",
                  outer="#f2f2f5", inner="#f2f2f5", pants="#5b5f73", shoes="#2d2d3a",
                  acc=["glasses", "tie"], tie="#7c4dc4"),
    # Sofia — ficha DIAREN: cabelo preto ondulado curto, pele parda, olhos laranja, estilo grunge
    "sofia": dict(skin="#b97b53", hair="#1e1a22", hair_style="wavy", eyes="#f08a24",
                  outer="#2a2630", inner="#d9442e", pants="#33303a", shoes="#c8402a",
                  acc=["stripe", "bracelet"], bracelet="#f08a24"),
    # provisórios
    "porteiro": dict(skin="#c58f66", hair="#3b3b46", hair_style="cap", eyes="#2d2d3a",
                     outer="#7d8794", inner="#7d8794", pants="#3d4658", shoes="#22222c",
                     acc=["mustache"], cap="#2e4a7d"),
    "cantina": dict(skin="#d9a27a", hair="#6b3f2a", hair_style="bun", eyes="#3a2a20",
                    outer="#f3f0e6", inner="#f3f0e6", pants="#6a5a8a", shoes="#2d2d3a",
                    acc=["apron"], apron="#e8b83a"),
    "player": dict(skin="#e3b48b", hair="#5a3a28", hair_style="short", eyes="#2f3f5a",
                   outer="#3b82d6", inner="#e8edf5", pants="#3a4256", shoes="#f2f2f5",
                   acc=["jacket_open"]),
}


def draw_legs(d, s, step, x_a, x_b):
    pants, shoes = hx(s["pants"]), hx(s["shoes"])
    a_end = 20 if step == 1 else 21
    b_end = 20 if step == 2 else 21
    rect(d, x_a, 18, x_a + 2, a_end, pants)
    rect(d, x_a, a_end + 1, x_a + 2, a_end + 1, shoes)
    rect(d, x_b, 18, x_b + 2, b_end, pants)
    rect(d, x_b, b_end + 1, x_b + 2, b_end + 1, shoes)


def frame_front(s, step):
    img, px, d = new_canvas(16, 24)
    skin, sk2 = hx(s["skin"]), shade(hx(s["skin"]), 0.82)
    hair, eyes = hx(s["hair"]), hx(s["eyes"])
    outer, inner = hx(s["outer"]), hx(s["inner"])
    acc = s["acc"]
    sw = {1: (-1, 1), 2: (1, -1)}.get(step, (0, 0))  # balanço dos braços
    draw_legs(d, s, step, 5, 8)
    # torso + braços
    rect(d, 4, 10, 11, 17, outer)
    rect(d, 3, 10 + sw[0], 3, 15 + sw[0], outer)
    rect(d, 12, 10 + sw[1], 12, 15 + sw[1], outer)
    rect(d, 3, 16 + sw[0], 3, 16 + sw[0], skin)
    rect(d, 12, 16 + sw[1], 12, 16 + sw[1], skin)
    if "jacket_open" in acc:
        rect(d, 6, 10, 9, 17, inner)
    if "tie" in acc:
        rect(d, 7, 10, 8, 14, hx(s["tie"]))
    if "stripe" in acc:
        rect(d, 6, 11, 9, 17, inner)
        rect(d, 6, 13, 9, 13, shade(inner, 0.7))
    if "apron" in acc:
        rect(d, 5, 12, 10, 17, hx(s["apron"]))
        rect(d, 5, 12, 10, 12, shade(hx(s["apron"]), 0.8))
    if "buttons" in acc:
        px[5, 12] = hx("#f2c94c"); px[10, 14] = hx("#4d8fe0"); px[5, 15] = hx("#e8e8f0")
    if "bracelet" in acc:
        px[3, 16 + sw[0]] = hx(s["bracelet"])
    # cabeça
    rect(d, 4, 3, 11, 9, skin)
    rect(d, 4, 9, 11, 9, sk2)
    px[6, 7] = eyes; px[9, 7] = eyes
    px[6, 6] = hx("#ffffff") if False else px[6, 6]
    px[7, 9] = shade(sk2, 0.75); px[8, 9] = shade(sk2, 0.75)
    if "glasses" in acc:
        g = hx("#2d2030")
        for x in (5, 6, 9, 10):
            px[x, 6] = g
            px[x, 8] = g
        px[5, 7] = g; px[7, 7] = g; px[8, 7] = g; px[10, 7] = g
    if "mustache" in acc:
        rect(d, 6, 8, 9, 8, shade(hair, 0.9))
    # cabelo / chapéu
    st = s["hair_style"]
    if st == "short":
        rect(d, 4, 2, 11, 4, hair); px[4, 5] = hair; px[11, 5] = hair
    elif st == "chanel":
        rect(d, 3, 2, 12, 5, hair); rect(d, 3, 6, 4, 11, hair); rect(d, 11, 6, 12, 11, hair)
        rect(d, 5, 4, 10, 4, hair)
    elif st == "wavy":
        rect(d, 4, 2, 11, 4, hair); rect(d, 3, 3, 3, 6, hair); rect(d, 12, 3, 12, 6, hair)
        px[4, 5] = hair; px[11, 5] = hair; px[5, 5] = hair; px[10, 5] = hair; px[7, 4] = hair
        px[4, 7] = hair; px[11, 7] = hair
    elif st == "cap":
        cap = hx(s["cap"])
        rect(d, 4, 2, 11, 4, cap); rect(d, 3, 5, 12, 5, shade(cap, 0.75))
    elif st == "bun":
        rect(d, 4, 2, 11, 4, hair); rect(d, 6, 0, 9, 1, hair); px[4, 5] = hair; px[11, 5] = hair
    return outline(img)


def frame_back(s, step):
    img, px, d = new_canvas(16, 24)
    skin = hx(s["skin"]); hair = hx(s["hair"])
    outer = hx(s["outer"])
    sw = {1: (-1, 1), 2: (1, -1)}.get(step, (0, 0))
    draw_legs(d, s, step, 5, 8)
    rect(d, 4, 10, 11, 17, outer)
    rect(d, 3, 10 + sw[0], 3, 15 + sw[0], outer)
    rect(d, 12, 10 + sw[1], 12, 15 + sw[1], outer)
    rect(d, 3, 16 + sw[0], 3, 16 + sw[0], skin)
    rect(d, 12, 16 + sw[1], 12, 16 + sw[1], skin)
    if "stripe" in s["acc"]:
        rect(d, 6, 12, 9, 12, hx(s["inner"]))
    if "apron" in s["acc"]:
        rect(d, 5, 14, 10, 14, hx(s["apron"]))  # laço do avental
    rect(d, 4, 3, 11, 9, skin)
    st = s["hair_style"]
    if st == "chanel":
        rect(d, 3, 2, 12, 11, hair)
    elif st == "cap":
        cap = hx(s["cap"]); rect(d, 4, 2, 11, 4, cap); rect(d, 4, 5, 11, 7, hair)
    elif st == "wavy":
        rect(d, 3, 2, 12, 8, hair); px[3, 8] = (0, 0, 0, 0); px[12, 8] = (0, 0, 0, 0)
    elif st == "bun":
        rect(d, 4, 2, 11, 8, hair); rect(d, 6, 0, 9, 1, hair)
    else:
        rect(d, 4, 2, 11, 7, hair)
    return outline(img)


def frame_side(s, step):
    """Olhando para a ESQUERDA (a direita é espelhada)."""
    img, px, d = new_canvas(16, 24)
    skin, sk2 = hx(s["skin"]), shade(hx(s["skin"]), 0.82)
    hair, eyes = hx(s["hair"]), hx(s["eyes"])
    outer, inner = hx(s["outer"]), hx(s["inner"])
    acc = s["acc"]
    pants, shoes = hx(s["pants"]), hx(s["shoes"])
    f_end = 20 if step == 1 else 21
    b_end = 20 if step == 2 else 21
    rect(d, 5, 18, 7, b_end, shade(pants, 0.85)); rect(d, 5, b_end + 1, 7, b_end + 1, shade(shoes, 0.85))
    rect(d, 7, 18, 9, f_end, pants); rect(d, 6, f_end + 1, 9, f_end + 1, shoes)
    rect(d, 5, 10, 10, 17, outer)
    if "jacket_open" in acc:
        rect(d, 5, 10, 5, 17, inner)
    if "apron" in acc:
        rect(d, 5, 12, 8, 17, hx(s["apron"]))
    if "stripe" in acc:
        rect(d, 5, 13, 5, 17, inner)
    if "tie" in acc:
        rect(d, 5, 10, 5, 13, hx(s["tie"]))
    arm = {1: 1, 2: -1}.get(step, 0)
    rect(d, 6 + arm, 10, 8 + arm, 15, shade(outer, 0.88))
    rect(d, 6 + arm, 16, 8 + arm, 16, skin)
    if "bracelet" in acc:
        px[7 + arm, 16] = hx(s["bracelet"])
    if "buttons" in acc:
        px[5, 12] = hx("#f2c94c"); px[5, 15] = hx("#4d8fe0")
    rect(d, 4, 3, 10, 9, skin)
    rect(d, 4, 9, 10, 9, sk2)
    px[5, 7] = eyes
    px[4, 8] = shade(skin, 0.9)
    if "glasses" in acc:
        g = hx("#2d2030"); px[4, 7] = g; px[5, 6] = g; px[5, 8] = g; px[6, 7] = g; px[7, 7] = g; px[8, 7] = g
    if "mustache" in acc:
        rect(d, 4, 8, 5, 8, shade(hair, 0.9))
    st = s["hair_style"]
    if st == "short":
        rect(d, 4, 2, 10, 4, hair); rect(d, 8, 5, 10, 8, hair)
    elif st == "chanel":
        rect(d, 4, 2, 11, 4, hair); rect(d, 7, 5, 11, 11, hair); px[4, 5] = hair
    elif st == "wavy":
        rect(d, 4, 2, 11, 4, hair); rect(d, 8, 5, 11, 8, hair); px[9, 9] = hair; px[4, 5] = hair
    elif st == "cap":
        cap = hx(s["cap"]); rect(d, 4, 2, 10, 4, cap); rect(d, 2, 5, 5, 5, shade(cap, 0.75)); rect(d, 8, 5, 10, 7, hair)
    elif st == "bun":
        rect(d, 4, 2, 10, 4, hair); rect(d, 8, 5, 10, 7, hair); rect(d, 8, 0, 11, 2, hair)
    return outline(img)


def build_sheet(s):
    sheet = Image.new("RGBA", (48, 96), (0, 0, 0, 0))
    for col in range(3):
        down = frame_front(s, col); back = frame_back(s, col)
        left = frame_side(s, col); right = left.transpose(Image.FLIP_LEFT_RIGHT)
        for row, fr in enumerate((down, left, right, back)):
            sheet.paste(fr, (col * 16, row * 24))
    return sheet




def breath_frame(idle):
    """Frame de 'respiração': tronco e cabeça 1px mais baixos (pernas fixas)."""
    out = Image.new("RGBA", idle.size, (0, 0, 0, 0))
    upper = idle.crop((0, 0, idle.width, 18))
    lower = idle.crop((0, 18, idle.width, idle.height))
    out.paste(lower, (0, 18))
    out.alpha_composite(upper, (0, 1))
    return out


def build_sheet(s):
    sheet = Image.new("RGBA", (64, 96), (0, 0, 0, 0))
    for col in range(3):
        down = frame_front(s, col); back = frame_back(s, col)
        left = frame_side(s, col); right = left.transpose(Image.FLIP_LEFT_RIGHT)
        for row, fr in enumerate((down, left, right, back)):
            sheet.paste(fr, (col * 16, row * 24))
    for row in range(4):  # coluna 3 = respiração (a partir do parado)
        idle = sheet.crop((0, row * 24, 16, row * 24 + 24))
        sheet.paste(breath_frame(idle), (48, row * 24))
    return sheet


EMOTIONS = ["neutro", "feliz", "bravo", "surpreso"]


def faceset(s, emo="neutro"):
    img, px, d = new_canvas(24, 24)
    skin, sk2 = hx(s["skin"]), shade(hx(s["skin"]), 0.82)
    hair, eyes = hx(s["hair"]), hx(s["eyes"])
    outer, inner = hx(s["outer"]), hx(s["inner"])
    acc = s["acc"]
    white = hx("#ffffff")
    mouth = hx("#a8473f")
    rect(d, 3, 19, 20, 23, outer)
    if "jacket_open" in acc:
        rect(d, 9, 19, 14, 23, inner)
    if "tie" in acc:
        rect(d, 11, 19, 12, 23, hx(s["tie"]))
    if "stripe" in acc:
        rect(d, 9, 19, 14, 23, inner)
    if "apron" in acc:
        rect(d, 7, 21, 16, 23, hx(s["apron"]))
    rect(d, 10, 17, 13, 19, sk2)
    rect(d, 6, 5, 17, 17, skin)
    rect(d, 7, 17, 16, 17, sk2)
    brow = shade(hair, 0.8) if s["hair_style"] != "cap" else shade(hx(s["hair"]), 0.9)
    # olhos
    for x, ex in ((8, 8), (14, 14)):
        if emo == "feliz":
            px[x, 12] = eyes; px[x + 1, 12] = eyes; px[x, 11] = eyes if False else px[x, 11]
            px[x + 1, 11] = skin; px[x, 11] = skin
            px[x, 12] = INK; px[x + 1, 12] = INK; px[x - 0, 11] = INK if x == 8 else skin; px[x + 1, 11] = INK if x == 14 else skin
        elif emo == "surpreso":
            rect(d, x, 10, x + 1, 12, white)
            px[x + (0 if x == 8 else 1), 11] = eyes
            px[x + (0 if x == 8 else 1), 12] = eyes
        else:
            rect(d, x, 11, x + 1, 12, white)
            px[x + (0 if x == 8 else 1), 11] = eyes
            px[x + (0 if x == 8 else 1), 12] = eyes
    # sobrancelhas
    if emo == "bravo":
        px[8, 9] = brow; px[9, 10] = brow; px[15, 9] = brow; px[14, 10] = brow
        px[8, 10] = brow if False else px[8, 10]
    elif emo == "surpreso":
        rect(d, 8, 8, 9, 8, brow); rect(d, 14, 8, 15, 8, brow)
    elif emo == "feliz":
        rect(d, 8, 9, 9, 9, brow); rect(d, 14, 9, 15, 9, brow)
    else:
        rect(d, 8, 9, 9, 9, brow) if "glasses" not in acc else None
        rect(d, 14, 9, 15, 9, brow) if "glasses" not in acc else None
    # boca
    if emo == "feliz":
        px[9, 14] = mouth; px[14, 14] = mouth; rect(d, 10, 15, 13, 15, mouth); rect(d, 10, 14, 13, 14, white)
    elif emo == "bravo":
        rect(d, 10, 15, 13, 15, mouth); px[10, 16] = mouth; px[13, 16] = mouth
    elif emo == "surpreso":
        rect(d, 11, 14, 12, 16, mouth)
    else:
        px[10, 14] = mouth; px[13, 14] = mouth; rect(d, 11, 15, 12, 15, mouth)
    px[11, 13] = shade(skin, 0.9)
    if "glasses" in acc:
        g = hx("#2d2030")
        for x0 in (7, 13):
            rect(d, x0, 10, x0 + 3, 10, g); rect(d, x0, 13, x0 + 3, 13, g)
            rect(d, x0, 10, x0, 13, g); rect(d, x0 + 3, 10, x0 + 3, 13, g)
        rect(d, 11, 11, 12, 11, g)
    if "mustache" in acc:
        rect(d, 9, 14, 14, 14, shade(hair, 0.9))
    st = s["hair_style"]
    if st == "short":
        rect(d, 5, 3, 18, 6, hair); rect(d, 5, 7, 6, 9, hair); rect(d, 17, 7, 18, 9, hair)
    elif st == "chanel":
        rect(d, 4, 3, 19, 6, hair); rect(d, 4, 7, 6, 19, hair); rect(d, 17, 7, 19, 19, hair); rect(d, 7, 6, 16, 7, hair)
    elif st == "wavy":
        rect(d, 5, 3, 18, 6, hair); rect(d, 4, 5, 5, 10, hair); rect(d, 18, 5, 19, 10, hair)
        px[6, 7] = hair; px[9, 7] = hair; px[14, 7] = hair; px[17, 7] = hair; px[7, 8] = hair; px[16, 8] = hair
    elif st == "cap":
        cap = hx(s["cap"])
        rect(d, 5, 3, 18, 6, cap); rect(d, 4, 7, 19, 7, shade(cap, 0.75)); rect(d, 5, 8, 6, 10, hair); rect(d, 17, 8, 18, 10, hair)
    elif st == "bun":
        rect(d, 5, 3, 18, 6, hair); rect(d, 5, 7, 6, 10, hair); rect(d, 17, 7, 18, 10, hair); rect(d, 9, 0, 14, 2, hair)
    outline(img)
    return img.resize((48, 48), Image.NEAREST)


def build_all():
    sheets, faces = {}, {}
    for cid, spec in SPECS.items():
        sheets[cid] = build_sheet(spec)
        save(sheets[cid], f"assets/characters/{cid}.png")
        for emo in EMOTIONS:
            f = faceset(spec, emo)
            name = cid if emo == "neutro" else f"{cid}_{emo}"
            save(f, f"assets/ui/faces/{name}.png")
            faces[name] = f
    # sombra projetada (elipse suave) — usada sob jogador e NPCs
    sh = Cv(16, 6)
    sh.ell(1, 1, 14, 4, (0, 0, 0, 70)); sh.ell(3, 2, 12, 3, (0, 0, 0, 40))
    save(sh.img, "assets/characters/shadow.png")
    return sheets, faces
