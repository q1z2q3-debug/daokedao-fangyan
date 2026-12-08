# -*- coding: utf-8 -*-
"""图一：纸本（1328×699），Pillow 分层手绘。
画布 760×400，三倍超采（SS=3），落盘 resize 1328×699。
五色：纸(245,238,222) 墨(52,48,44) 淡(118,112,102) 赭(164,92,48) 白(250,247,240)
用法：python3 scripts/fig/scene.py [n...]
"""
import os, sys, random, math
from PIL import Image, ImageDraw, ImageFont

SERIF = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc'
SERIF_B = '/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc'
W, H, SS = 760, 400, 3
KW = 0.95
PAPER = (245, 238, 222)
INK = (52, 48, 44)
FADE = (118, 112, 102)
ZHE = (164, 92, 48)
WHITE = (250, 247, 240)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'assets', 'fig1')


def canvas():
    img = Image.new('RGB', (int(W * SS), int(H * SS)), PAPER)
    d = ImageDraw.Draw(img)
    rnd = random.Random(20261208)
    for _ in range(int(9000 * KW)):
        x, y = rnd.randrange(img.width), rnd.randrange(img.height)
        c = rnd.randrange(18)
        d.point((x, y), fill=(236 - c, 229 - c, 212 - c))
    for _ in range(240):
        x, y = rnd.randrange(img.width), rnd.randrange(img.height)
        r = rnd.randrange(30, 130) * SS // 3
        d.ellipse([x - r, y - r, x + r, y + r], outline=(238, 231, 214))
    return img, d


def P(x, y):
    return (int(x * SS), int(y * SS))


def ink(d, pts, w=2.2, col=INK, jit=0.7):
    rnd = random.Random(hash(tuple(pts[:3])) % 99991)
    for k in range(2):
        pp = []
        for (x, y) in pts:
            pp.append(P(x + rnd.uniform(-jit, jit), y + rnd.uniform(-jit, jit)))
        d.line(pp, fill=col, width=max(1, int(w * SS * 0.7)))


def arc(d, cx, cy, r, a0, a1, w=2.0, col=INK):
    d.arc([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS],
          a0, a1, fill=col, width=max(1, int(w * SS * 0.7)))


def line(d, x0, y0, x1, y1, w=1.8, col=INK):
    d.line([P(x0, y0), P(x1, y1)], fill=col, width=max(1, int(w * SS * 0.7)))


def box(d, x0, y0, x1, y1, w=1.8, col=INK):
    ink(d, [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)], w=w, col=col)


def dot(d, x, y, r=3, col=ZHE):
    d.ellipse([x * SS - r * SS, y * SS - r * SS, x * SS + r * SS, y * SS + r * SS], fill=col)


def txt(d, x, y, s, size=22, col=INK, bold=False, anchor='mm'):
    f = ImageFont.truetype(SERIF_B if bold else SERIF, int(size * SS))
    d.text((x * SS, y * SS), s, font=f, fill=col, anchor=anchor)


def caption(d, x, y, s, size=15, col=FADE):
    f = ImageFont.truetype(SERIF, int(size * SS))
    for i, ch in enumerate(s):
        d.text((x * SS, (y + i * size * 1.12) * SS), ch, font=f, fill=col, anchor='mt')


def seal(d, x, y, s=26):
    d.rectangle([x * SS, y * SS, (x + s) * SS, (y + s) * SS], fill=ZHE)
    f = ImageFont.truetype(SERIF, int(s * 0.62 * SS))
    d.text(((x + s / 2) * SS, ((y + s * 0.28) * SS)), '潤', font=f, fill=PAPER, anchor='mm')
    d.text(((x + s / 2) * SS, ((y + s * 0.74) * SS)), '澤', font=f, fill=PAPER, anchor='mm')


# ---------- 场景 ----------

def sc_yuxuan(d):
    """001 卷一：輶轩采语。左车右简，四面地名以细线汇于简卷。"""
    txt(d, 300, 28, '方言第一　輶軒采語　四面之語，一车归简', 13, FADE)
    # 车（左侧，侧面简笔）
    for cx in (104, 196):
        arc(d, cx, 268, 26, 0, 360, w=2.2)
        arc(d, cx, 268, 20, 0, 360, w=0.9, col=FADE)
        for a in range(0, 360, 60):
            rad = math.radians(a)
            line(d, cx, 268, cx + 20 * math.cos(rad), 268 + 20 * math.sin(rad), w=0.8, col=FADE)
        dot(d, cx, 268, 2.6)
    box(d, 82, 192, 214, 238, w=2.0)
    ink(d, [(82, 212), (214, 212)], w=0.8, col=FADE)
    ink(d, [(214, 222), (248, 226)], w=1.8)                 # 辕
    ink(d, [(242, 218), (242, 236), (258, 238)], w=1.2, col=FADE)   # 轭
    ink(d, [(88, 192), (86, 180), (110, 172), (148, 170), (186, 172), (210, 180), (208, 192)], w=1.6)  # 盖
    txt(d, 148, 312, '輶　軒', 12, FADE)
    # 简卷（右侧）
    for i in range(9):
        x = 470 + i * 14
        box(d, x, 150, x + 10, 288, w=0.7, col=FADE)
    ink(d, [(466, 196), (598, 196)], w=1.2, col=ZHE)
    ink(d, [(466, 250), (598, 250)], w=1.2, col=ZHE)
    txt(d, 532, 138, '所　采', 12, FADE)
    txt(d, 532, 308, '绝代语・别国方言', 11, FADE)
    # 四面地名，细线汇向简卷左缘
    places = [('秦晉', 74, 74), ('趙魏燕代', 268, 62), ('齊魯宋衞', 430, 66),
              ('陳楚', 660, 132), ('吳揚', 660, 214), ('朝鮮洌水', 640, 286)]
    for (s2, x, y) in places:
        txt(d, x, y, s2, 13, INK)
        dot(d, x, y + 12, 2.0, FADE)
        ink(d, [(x + (4 if x < 330 else -4), y + 16), (470, 196 + (y - 74) * 0.22)], w=0.7, col=ZHE, jit=0.25)
    # 车与简之间一线：采得而载归
    ink(d, [(262, 222), (466, 222)], w=1.0, col=ZHE, jit=0.3)
    txt(d, 354, 204, '載　歸', 10, FADE)
    caption(d, 700, 60, '方言卷一　輶軒使者')
    seal(d, 676, 316)


def sc_mei(d):
    """002 卷二：四层之美。一立影，四线分指貌、状、色、心。"""
    txt(d, 300, 28, '方言第二　四層之美　貌・狀・色・心', 13, FADE)
    # 立影：髻、头、面廓、颈、肩、身、腰、足
    arc(d, 300, 116, 17, 0, 360, w=2.0)
    arc(d, 292, 94, 8, 0, 360, w=1.4, col=ZHE)
    ink(d, [(312, 104), (317, 114), (312, 122), (314, 130)], w=1.4)   # 鼻唇廓
    ink(d, [(300, 133), (297, 150)], w=1.4)                            # 颈
    ink(d, [(297, 150), (272, 160), (262, 200), (268, 236), (276, 272), (272, 306)], w=1.7)   # 背
    ink(d, [(300, 154), (326, 164), (330, 204), (324, 242), (330, 276), (328, 306)], w=1.7)   # 胸
    ink(d, [(262, 224), (330, 224)], w=1.0, col=FADE)                  # 腰
    ink(d, [(276, 272), (324, 272)], w=0.9, col=FADE)
    dot(d, 300, 192, 3.4, ZHE)                                          # 美心
    # 四注：各一水平短线
    for (y, t) in [(112, '美貌　娥'), (168, '美狀　窕'), (192, '美心　窈'), (252, '美色　豔')]:
        txt(d, 372, y, t, 13, ZHE, anchor='lm')
        ink(d, [(336, y), (362, y)], w=0.9, col=ZHE, jit=0.2)
    # 左列四地
    for i2, t in enumerate(['吳楚衡淮　曰娃', '南楚之外　曰嫷', '宋衞晉鄭　曰豔', '陳楚周南　曰窕']):
        txt(d, 56, 122 + i2 * 44, t, 13, INK, anchor='lm')
    txt(d, 300, 340, '橫者為地　縱者為層', 12, FADE)
    caption(d, 700, 60, '方言卷二　容色形體')
    seal(d, 676, 316)


def sc_sheng(d):
    """003 卷三：生—化—尽。左双产襁褓，中卵破出雏，右空器。"""
    txt(d, 300, 28, '方言第三　生・化・盡　三關相貫', 13, FADE)
    # 左：双产（两襁褓）
    for x in (108, 176):
        ink(d, [(x - 22, 232), (x - 22, 214), (x - 10, 200), (x + 10, 200), (x + 22, 214), (x + 22, 232)], w=1.8)
        arc(d, x, 190, 12, 0, 360, w=1.6)
        ink(d, [(x - 14, 218), (x + 14, 218)], w=0.8, col=ZHE)
        ink(d, [(x - 12, 228), (x + 12, 228)], w=0.8, col=ZHE)
    txt(d, 142, 262, '雙產　釐孳・僆子・孿生', 12, FADE)
    # 中：卵三枚，一枚破
    for (x, y) in [(300, 250), (348, 250)]:
        d.ellipse([(x - 15) * SS, (y - 22) * SS, (x + 15) * SS, (y + 22) * SS], outline=INK, width=int(1.6 * SS * 0.7))
    # 破壳一枚：上半裂，雏头出
    d.ellipse([(420 - 15) * SS, (250 - 22) * SS, (420 + 15) * SS, (250 + 22) * SS], outline=INK, width=int(1.6 * SS * 0.7))
    ink(d, [(404, 238), (410, 244), (416, 236), (424, 244), (432, 236), (436, 246)], w=1.4, col=ZHE)
    arc(d, 420, 226, 9, 0, 360, w=1.4)
    dot(d, 416, 226, 1.8)
    ink(d, [(428, 228), (434, 232), (428, 236)], w=1.0, col=ZHE)  # 喙
    ink(d, [(420, 235), (420, 240)], w=1.2)
    txt(d, 360, 292, '涅　雞伏卵而未孚，始化之時', 12, FADE)
    # 右：空器（鋌）
    ink(d, [(556, 232), (562, 200), (620, 200), (626, 232)], w=1.8)
    ink(d, [(556, 232), (626, 232)], w=1.8)
    d.ellipse([(568) * SS, (196) * SS, (614) * SS, (214) * SS], outline=FADE, width=int(0.9 * SS * 0.7))
    t_line = [(566, 214)]
    ink(d, [(566, 214), (614, 214)], w=0.8, col=FADE)
    txt(d, 591, 262, '鋌　物空盡', 12, FADE)
    # 三段相连
    ink(d, [(210, 226), (276, 240)], w=0.8, col=FADE, jit=0.3)
    ink(d, [(446, 240), (546, 220)], w=0.8, col=FADE, jit=0.3)
    txt(d, 300, 340, '有始有轉，一生乃完', 12, FADE)
    caption(d, 700, 60, '方言卷三　人身始終')
    seal(d, 676, 316)


def sc_yi(d):
    """004 卷四：一衣之制，拆袖领裾衽，另置三缺。"""
    txt(d, 300, 28, '方言第四　一衣之制　缺一名異', 13, FADE)
    # 交领
    ink(d, [(292, 152), (330, 196)], w=1.8)
    ink(d, [(368, 152), (330, 196)], w=1.8)
    # 身
    ink(d, [(292, 152), (292, 316)], w=1.6)
    ink(d, [(368, 152), (368, 316)], w=1.6)
    # 左袖
    ink(d, [(292, 200), (206, 210), (206, 252), (292, 246)], w=1.6)
    # 右袖
    ink(d, [(368, 200), (454, 210), (454, 252), (368, 246)], w=1.6)
    # 下缘
    ink(d, [(292, 316), (368, 316)], w=1.8)
    ink(d, [(296, 308), (364, 308)], w=0.8, col=ZHE)
    # 部件标注
    txt(d, 330, 140, '領', 12, FADE)
    txt(d, 440, 200, '袖', 12, FADE)
    txt(d, 386, 330, '裾', 12, FADE)
    txt(d, 258, 186, '衽', 12, FADE)
    ink(d, [(330, 146), (330, 152)], w=0.7, col=FADE, jit=0.2)
    ink(d, [(440, 214), (436, 218)], w=0.7, col=FADE, jit=0.2)
    ink(d, [(384, 318), (376, 312)], w=0.7, col=FADE, jit=0.2)
    ink(d, [(272, 188), (286, 176)], w=0.7, col=FADE, jit=0.2)
    txt(d, 330, 356, '有袌・有袂・有緣・有踦', 11, FADE)

    # 三缺
    xs = (524, 590, 656)
    for x in xs:
        ink(d, [(x - 30, 162), (min(x + 30, 686), 162)], w=0.6, col=FADE)
        ink(d, [(x - 30, 292), (min(x + 30, 686), 292)], w=0.6, col=FADE)
        ink(d, [(x - 18, 182), (x, 214), (x + 18, 182)], w=1.3)
        ink(d, [(x - 18, 182), (x - 18, 262)], w=1.1)
        ink(d, [(x + 18, 182), (x + 18, 262)], w=1.1)
    # 一：无袂（左右袖皆缺）
    ink(d, [(xs[0] - 18, 264), (xs[0] + 18, 264)], w=1.1)
    txt(d, xs[0], 310, '無袂　䙃', 10, FADE)
    # 二：无缘（底边虚断）
    for k in range(0, 41, 9):
        ink(d, [(xs[1] - 18 + k, 264), (xs[1] - 12 + k, 264)], w=0.9, col=ZHE)
    txt(d, xs[1], 310, '無緣　襤', 10, FADE)
    # 三：无裆（下分两管而中空）
    ink(d, [(xs[2] - 12, 220), (xs[2] - 12, 264)], w=1.0)
    ink(d, [(xs[2] + 12, 220), (xs[2] + 12, 264)], w=1.0)
    ink(d, [(xs[2] - 18, 264), (xs[2] - 4, 264)], w=1.0)
    ink(d, [(xs[2] + 4, 264), (xs[2] + 18, 264)], w=1.0)
    txt(d, xs[2], 310, '無踦　襣', 10, FADE)
    txt(d, 574, 344, '缺一制，故別其名', 11, FADE)
    caption(d, 700, 60, '方言卷四　衣制有無')
    seal(d, 676, 316)


def sc_qi(d):
    """005 卷五：四器一席，釡甑桮瓮各标其名。"""
    txt(d, 300, 28, '方言第五　四器　以用分名', 13, FADE)
    # 釡（三足两耳）
    ink(d, [(122, 214), (122, 272), (178, 272), (178, 214)], w=1.8)
    ink(d, [(122, 214), (178, 214)], w=1.6)
    ink(d, [(122, 222), (108, 214), (108, 226)], w=1.4)
    ink(d, [(178, 222), (192, 214), (192, 226)], w=1.4)
    for x in (130, 150, 170):
        ink(d, [(x, 272), (x - 3, 286)], w=1.2)
    txt(d, 150, 304, '釡　鍑', 11, FADE)
    txt(d, 150, 324, '錪・鉼・錡・鬲', 10, FADE)
    # 甑（带箄）
    ink(d, [(258, 196), (258, 272), (322, 272), (322, 196)], w=1.8)
    ink(d, [(258, 196), (322, 196)], w=1.6)
    ink(d, [(258, 236), (322, 236)], w=0.9, col=ZHE)
    for k in range(0, 61, 7):
        ink(d, [(262 + k, 262), (266 + k, 262)], w=0.8, col=FADE)
    txt(d, 290, 304, '甑　甗', 11, FADE)
    txt(d, 290, 324, '酢餾', 10, FADE)
    # 桮
    ink(d, [(404, 216), (404, 264), (436, 264), (436, 216)], w=1.7)
    ink(d, [(404, 216), (436, 216)], w=1.4)
    ink(d, [(416, 264), (416, 276), (424, 276), (424, 264)], w=1.2)
    ink(d, [(404, 224), (436, 224)], w=0.7, col=ZHE)
    txt(d, 420, 304, '桮　椷・盞', 11, FADE)
    txt(d, 420, 324, '䀀・閜', 10, FADE)
    # 瓮
    ink(d, [(534, 202), (586, 202), (598, 240), (592, 272), (584, 286)], w=1.8)
    ink(d, [(534, 202), (522, 240), (528, 272), (536, 286)], w=1.8)
    ink(d, [(532, 196), (588, 196)], w=1.4)
    ink(d, [(536, 286), (584, 286)], w=1.4)
    txt(d, 560, 304, '瓮　甖', 11, FADE)
    txt(d, 560, 324, '甀・瓿甊・瓭', 10, FADE)
    txt(d, 330, 356, '大者甀　中者瓿甊　小者瓭', 11, FADE)
    caption(d, 700, 60, '方言卷五　器以用分')
    seal(d, 676, 316)


def sc_song(d):
    """006 卷六：聳之两面，左劝右聋。"""
    txt(d, 300, 26, '方言第六　一字兩面　聳', 13, FADE)
    # 左人：前倾作劝
    arc(d, 208, 176, 17, 0, 360, w=1.7)
    ink(d, [(196, 190), (190, 214)], w=1.5)
    ink(d, [(220, 190), (226, 214)], w=1.5)
    ink(d, [(190, 214), (198, 302)], w=1.6)
    ink(d, [(226, 214), (218, 302)], w=1.6)
    arc(d, 208, 176, 17, 300, 360, w=1.7, col=ZHE)
    ink(d, [(226, 220), (262, 206), (270, 214)], w=1.3, col=ZHE)
    txt(d, 208, 326, '欲　相勸', 11, FADE)
    txt(d, 208, 346, '中本不欲，旁人勸之亦曰聳', 10, FADE)
    # 右人：侧耳而断
    arc(d, 448, 176, 17, 0, 360, w=1.7)
    ink(d, [(436, 190), (430, 214)], w=1.5)
    ink(d, [(460, 190), (466, 214)], w=1.5)
    ink(d, [(430, 214), (438, 302)], w=1.6)
    ink(d, [(466, 214), (458, 302)], w=1.6)
    arc(d, 464, 176, 8, 270, 90, w=1.4, col=ZHE)
    for x0 in (474, 486, 498):
        ink(d, [(x0, 172), (x0 + 6, 172)], w=0.8, col=FADE)
    ink(d, [(478, 160), (492, 152)], w=1.0, col=ZHE)
    txt(d, 448, 326, '聾　不聞', 11, FADE)
    txt(d, 448, 346, '半聾・生聾・雙聾・甚聾　各分其名', 10, FADE)
    # 中：聳
    txt(d, 328, 120, '聳', 26, INK)
    ink(d, [(320, 132), (238, 158)], w=1.0, col=ZHE)
    ink(d, [(340, 132), (422, 158)], w=1.0, col=ZHE)
    txt(d, 328, 200, '一字兩訓，不相調和', 11, FADE)
    caption(d, 700, 60, '方言卷六　聳之兩面')
    seal(d, 676, 316)


def sc_huo(d):
    """007 卷七：火候三象，釜火／甑气／日下谷。"""
    txt(d, 300, 26, '方言第七　火候三象　熟分四候', 13, FADE)
    # 左：灶与釜
    ink(d, [(104, 296), (200, 296), (200, 310), (104, 310)], w=1.3)
    arc(d, 152, 244, 34, 0, 180, w=1.7)
    ink(d, [(118, 244), (186, 244)], w=1.5)
    ink(d, [(118, 236), (186, 236)], w=0.9)
    ink(d, [(104, 240), (112, 230), (116, 242)], w=1.1)
    ink(d, [(200, 240), (192, 230), (188, 242)], w=1.1)
    for x0 in (134, 152, 170):
        ink(d, [(x0, 294), (x0 + 7, 282), (x0 - 1, 270), (x0 + 6, 256)], w=1.2, col=ZHE)
    txt(d, 152, 336, '釜　熬・煎・鞏', 11, FADE)
    txt(d, 152, 356, '火熟曰爛', 10, FADE)
    # 中：甑与气
    ink(d, [(300, 196), (360, 196), (360, 296), (300, 296)], w=1.7)
    ink(d, [(300, 196), (360, 196)], w=1.4)
    ink(d, [(300, 236), (360, 236)], w=0.8, col=ZHE)
    for k in range(3):
        x0 = 316 + k * 16
        ink(d, [(x0, 186), (x0 - 6, 168), (x0 + 4, 148), (x0 - 6, 128), (x0 + 3, 110)], w=1.0, col=ZHE)
    txt(d, 330, 336, '甑　胹・飪・亨', 11, FADE)
    txt(d, 330, 356, '氣熟曰糦　久熟曰酋', 10, FADE)
    # 右：日与谷
    arc(d, 566, 176, 26, 0, 360, w=1.6)
    for a in (200, 240, 280, 320, 20, 60, 100, 140):
        import math
        rad = math.pi * a / 180.0
        ink(d, [(566 + 30 * math.cos(rad), 176 + 30 * math.sin(rad)),
                (566 + 38 * math.cos(rad), 176 + 38 * math.sin(rad))], w=0.9, col=FADE)
    for row in range(4):
        for col in range(6):
            dot(d, 504 + col * 20, 238 + row * 16, 1.6)
    txt(d, 566, 336, '曬・晞・膊', 11, FADE)
    txt(d, 566, 356, '穀熟曰酷', 10, FADE)
    caption(d, 700, 60, '方言卷七　火候四候')
    seal(d, 676, 316)


def sc_hu(d):
    """008 卷八：虎之侧影，三名并标。"""
    txt(d, 300, 26, '方言第八　虎之三名　以諱為名', 13, FADE)
    ink(d, [(80, 314), (640, 314)], w=0.6, col=FADE)
    # 身（闭合轮廓）
    ink(d, [(252, 200), (312, 192), (390, 194), (432, 210), (452, 232)], w=1.9)
    ink(d, [(452, 232), (446, 258), (400, 268), (320, 268), (264, 246)], w=1.7)
    ink(d, [(264, 246), (252, 200)], w=1.6)
    # 头
    d.ellipse([198 * SS, 190 * SS, 252 * SS, 236 * SS], outline=INK, width=int(1.6 * SS * 0.7))
    ink(d, [(214, 190), (222, 178), (230, 190)], w=1.2)
    dot(d, 210, 212, 2.0)
    ink(d, [(196, 224), (206, 229)], w=1.1)
    ink(d, [(206, 232), (214, 226)], w=1.0)
    # 腿（两折）
    for (x0, x1) in ((268, 262), (420, 414)):
        ink(d, [(x0, 264), (x1, 296), (x1 + 8, 308)], w=1.5)
        ink(d, [(x0 + 26, 266), (x0 + 24, 300), (x0 + 32, 310)], w=1.4)
    # 尾
    ink(d, [(452, 234), (498, 250), (534, 236), (548, 258)], w=1.5)
    # 斑
    for k in range(7):
        x0 = 300 + k * 20
        ink(d, [(x0, 198), (x0 + 9, 214)], w=1.2, col=ZHE)
    txt(d, 214, 172, '李耳　江淮南楚', 10, FADE)
    txt(d, 152, 340, '李父　陳魏宋楚', 11, FADE)
    txt(d, 520, 340, '伯都　關東西', 11, FADE)
    txt(d, 300, 364, '虎食物值耳即止，以觸其諱故', 10, FADE)
    caption(d, 700, 60, '方言卷八　獸鳥名源')
    seal(d, 676, 316)


def sc_ji(d):
    """009 卷九：一戟之部，三镞之形。"""
    txt(d, 300, 26, '方言第九　一戟之部　按鏃分名', 13, FADE)
    # 柄（竖）
    ink(d, [(330, 322), (330, 138)], w=2.1)
    # 主刺
    ink(d, [(330, 138), (318, 106), (330, 88), (342, 106), (330, 138)], w=1.8)
    # 右横枝
    ink(d, [(330, 176), (392, 154), (398, 162)], w=1.7)
    ink(d, [(330, 176), (386, 168)], w=1.2)
    # 左小枝
    ink(d, [(330, 206), (286, 188), (280, 196)], w=1.5)
    # 鐏
    ink(d, [(330, 322), (330, 340)], w=1.6)
    ink(d, [(322, 322), (338, 322)], w=1.2)
    ink(d, [(324, 330), (336, 330)], w=1.0)
    txt(d, 300, 244, '柲', 12, FADE)
    txt(d, 306, 332, '鐏', 12, FADE)
    txt(d, 404, 158, '三刃枝', 11, FADE)
    txt(d, 330, 366, '戟　楚謂之孑　無刃謂之鏔', 11, FADE)
    # 三镞
    for (x, name, n) in ((552, '羊頭', 3), (616, '薄鐮', 2), (680, '穿孔', 2)):
        ink(d, [(x - 11, 224), (x, 262), (x + 11, 224)], w=1.5)
        ink(d, [(x, 262), (x, 286)], w=1.1)
        for k in range(n):
            ink(d, [(x - 6 + k * 6, 234), (x - 4 + k * 6, 246)], w=0.8, col=ZHE)
        txt(d, x, 306, name, 10, FADE)
    txt(d, 616, 340, '鏃　三鐮曰羊頭', 10, FADE)
    caption(d, 700, 60, '方言卷九　兵車舟')
    seal(d, 676, 316)


def sc_you(d):
    """010 卷十：江上一舟，游即是戏。"""
    txt(d, 300, 26, '方言第十　南楚江湘　游即是戲', 13, FADE)
    # 水波（在舟下）
    for (y, a) in ((300, 3), (312, 5), (324, 7)):
        pts = []
        x = 80
        up = True
        while x < 660:
            pts.append((x, y + (-a if up else a)))
            up = not up
            x += 30
        ink(d, pts, w=0.9, col=FADE, jit=0.2)
    # 水面线
    ink(d, [(80, 252), (660, 252)], w=0.6, col=FADE)
    # 舟
    arc(d, 350, 252, 70, 0, 180, w=1.9)
    ink(d, [(280, 252), (420, 252)], w=1.8)
    ink(d, [(280, 252), (266, 238)], w=1.5)
    ink(d, [(420, 252), (434, 238)], w=1.5)
    # 人（背影）
    arc(d, 350, 204, 12, 0, 360, w=1.6)
    ink(d, [(332, 222), (368, 222)], w=1.5)
    ink(d, [(334, 222), (338, 244)], w=1.1, col=FADE)
    ink(d, [(366, 222), (362, 244)], w=1.1, col=FADE)
    txt(d, 350, 348, '媱　愓　嬉', 14, INK)
    txt(d, 350, 372, '江沅之間謂戲爲媱', 10, FADE)
    # 远岸
    ink(d, [(520, 226), (668, 214)], w=0.9, col=FADE)
    caption(d, 700, 60, '方言卷十　南楚之語')
    seal(d, 676, 316)


def sc_chan(d):
    """011 卷十一：一蝉之形（俯视），四地之名。"""
    txt(d, 300, 26, '方言第十一　蟬之形　名近二十', 13, FADE)
    # 头
    d.ellipse([366 * SS, 160 * SS, 396 * SS, 178 * SS], outline=INK, width=int(1.4 * SS * 0.7))
    dot(d, 374, 168, 1.7)
    dot(d, 388, 168, 1.5)
    # 胸
    d.ellipse([362 * SS, 176 * SS, 400 * SS, 206 * SS], outline=INK, width=int(1.5 * SS * 0.7))
    # 腹
    ink(d, [(370, 202), (366, 268), (394, 268), (392, 202)], w=1.5)
    ink(d, [(366, 268), (394, 268)], w=1.2)
    ink(d, [(370, 220), (392, 220)], w=0.6, col=FADE)
    ink(d, [(368, 240), (393, 240)], w=0.6, col=FADE)
    # 双翅
    ink(d, [(366, 184), (334, 240), (344, 258), (376, 208)], w=1.2)
    ink(d, [(398, 184), (428, 240), (418, 258), (386, 208)], w=1.2)
    ink(d, [(358, 212), (342, 246)], w=0.6, col=FADE)
    ink(d, [(408, 212), (422, 246)], w=0.6, col=FADE)
    # 足
    for (x0, y0, x1, y1) in ((364, 210, 346, 236), (396, 210, 414, 236),
                             (366, 218, 352, 248), (394, 218, 408, 248)):
        ink(d, [(x0, y0), (x1, y1)], w=1.0)
    txt(d, 320, 344, '齊　螇螰　　楚　蟪蛄', 10, FADE)
    txt(d, 320, 364, '秦　蛥蚗　　關東　虭蟧', 10, FADE)
    caption(d, 700, 60, '方言卷十一　蟲名')
    seal(d, 676, 316)


SCENES = {1: sc_yuxuan, 2: sc_mei, 3: sc_sheng, 4: sc_yi, 5: sc_qi, 6: sc_song, 7: sc_huo, 8: sc_hu, 9: sc_ji, 10: sc_you, 11: sc_chan}


def build(n):
    img, d = canvas()
    SCENES[n](d)
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, '%03da-tu1.jpg' % n)
    img.resize((1328, 699), Image.LANCZOS).save(p, quality=92)
    print('fig1', n, '->', p)


if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or sorted(SCENES)
    for n in ns:
        build(n)
