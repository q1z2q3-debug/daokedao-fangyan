# -*- coding: utf-8 -*-
"""图二：义理 SVG，viewBox 760×400，纸墨五色，一图一断语。
用法：python3 scripts/fig/fig2.py [n...]
"""
import os, sys

PAPER = '#F5EEDE'
INK = '#34302C'
FADE = '#766C62'
ZHE = '#A45C30'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'docs', 'assets', 'fig2')


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;')


def T(x, y, s, size=18, col=INK, anchor='start', bold=False):
    w = ' font-weight="700"' if bold else ''
    return ('<text x="%d" y="%d" font-size="%d" fill="%s" text-anchor="%s"%s>%s</text>'
            % (x, y, size, col, anchor, w, esc(s)))


def R(x, y, w, h, sw=1.4, col=INK):
    return '<rect x="%d" y="%d" width="%d" height="%d" fill="none" stroke="%s" stroke-width="%s"/>' % (x, y, w, h, col, sw)


def L(x1, y1, x2, y2, sw=1.2, col=FADE, dash=None):
    d = ' stroke-dasharray="%s"' % dash if dash else ''
    return '<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="%s"%s/>' % (x1, y1, x2, y2, col, sw, d)


def DOT(x, y, r=3, col=ZHE):
    return '<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (x, y, r, col)


def arrow(x1, y1, x2, y2, col=FADE, sw=1.2):
    return L(x1, y1, x2, y2, sw, col) + '<path d="M%d,%d l-7,-3 l0,6 z" fill="%s"/>' % (x2, y2, col)


def frame():
    out = ['<rect x="0" y="0" width="760" height="400" fill="%s"/>' % PAPER]
    out.append(R(30, 20, 700, 360, 1.2, ZHE))
    out.append(R(38, 28, 684, 344, 0.6, ZHE))
    return out


def title_block(t):
    y = 62
    parts = []
    for ch in t:
        parts.append(T(700, y, ch, 17, FADE, 'middle'))
        y += 21
    return [''.join(parts)], y


def concl(y, s):
    return [L(120, y - 8, 640, y - 8, 0.6, ZHE), T(380, y + 22, s, 19, ZHE, 'middle', True)]


def seal():
    return ('<rect x="672" y="322" width="26" height="26" fill="%s"/>'
            '<text x="685" y="336" font-size="11" fill="%s" text-anchor="middle">潤</text>'
            '<text x="685" y="347" font-size="11" fill="%s" text-anchor="middle">澤</text>' % (ZHE, PAPER, PAPER))


# ---------- 帧 ----------

def f1():
    """001 卷一：地异而义同——上名、中义、下字。"""
    s, _ = title_block('方言第一　地異義同')
    # 上排：三地
    places = [('楚', 190), ('齊宋', 380), ('齊宋之間', 570)]
    for (lab, x) in places:
        w = 96 if lab != '齊宋之間' else 118
        s += [R(x - w // 2, 74, w, 34, 1.2, FADE), T(x, 98, lab, 14, FADE, 'middle')]
        s += [L(x, 108, 380, 168, 1.0)]
    # 中：一义
    s += [R(316, 168, 128, 46, 2.0), T(380, 199, '知', 24, INK, 'middle', True)]
    # 下排：三字
    words = [('黨', 190), ('曉', 380), ('哲', 570)]
    for (ch, x) in words:
        s += [R(x - 34, 258, 68, 40, 1.4), T(x, 285, ch, 20, INK, 'middle')]
        s += [L(380, 214, x, 258, 1.0, ZHE)]
    s += [T(190, 318, '楚謂之黨', 11, FADE, 'middle'),
          T(570, 318, '齊宋之間謂之哲', 11, FADE, 'middle'),
          T(380, 318, '齊宋或曰曉', 11, FADE, 'middle')]
    s += concl(344, '方者，非地之謂，乃語之謂')
    s += [seal()]
    return s


def f2():
    """002 卷二：丰非大乃貌——上大貌、中丰、下通语。"""
    s, _ = title_block('方言第二　非大乃貌')
    # 上：大貌
    s += [R(300, 74, 160, 38, 1.3, FADE), T(380, 99, '大　貌', 16, FADE, 'middle')]
    # 中：丰
    s += [R(310, 158, 140, 50, 2.2), T(380, 193, '豐', 26, INK, 'middle', True)]
    s += [L(380, 112, 380, 158, 1.2)]
    # 下：通语
    s += [R(316, 258, 128, 36, 1.4, ZHE), T(380, 283, '通　語', 15, ZHE, 'middle')]
    s += [L(380, 208, 380, 258, 1.2, ZHE)]
    # 左右：朦、厖
    for (ch, x, y) in [('朦', 196, 176), ('厖', 560, 176)]:
        s += [T(x, y, ch, 20, INK, 'middle')]
        s += [L(x + 26 if x < 380 else x - 26, y - 6, 310 if x < 380 else 450, 180, 1.0)]
    s += [T(196, 206, '秦晉', 11, FADE, 'middle'), T(560, 206, '秦晉', 11, FADE, 'middle')]
    s += [T(380, 324, '趙魏之郊、燕之北鄙　凡大人謂之豐人', 11, FADE, 'middle')]
    s += concl(344, '豐者，非大之謂，乃貌之謂')
    s += [seal()]
    return s


def f3():
    """003 卷三：生—役—尽 三关。"""
    s, _ = title_block('方言第三　生役盡')
    cols = [('生', 100, '釐孳・僆子・孿生', '涅　始化'), ('役', 355, '臧・獲・田儓', '奴婢丑稱'),
            ('盡', 600, '澌・鋌', '物空盡')]
    for (lab, x, up, dn) in cols:
        s += [R(x - 62, 96, 124, 44, 1.3, FADE), T(x, 124, up, 10, FADE, 'middle')]
        s += [R(x - 30, 172, 60, 46, 2.0), T(x, 203, lab, 24, INK, 'middle', True)]
        s += [L(x, 140, x, 172, 1.0)]
        s += [T(x, 244, dn, 11, FADE, 'middle')]
    for x in (160, 415):
        s += [L(x, 195, x + 70, 195, 1.2, ZHE)]
    s += [T(355, 288, '通語・轉語・丑稱　三處皆卷中關節', 11, FADE, 'middle')]
    s += concl(340, '生者，非產之謂，乃始之謂')
    s += [seal()]
    return s


def f4():
    """004 卷四：有／无，衣字总之。"""
    s, _ = title_block('方言第四　衣制有無')
    s += [R(120, 96, 520, 40, 1.3, FADE)]
    s += [T(380, 122, '有：有袌　有袂　有緣　有踦', 11, FADE, 'middle')]
    s += [R(278, 168, 204, 52, 2.2)]
    s += [T(380, 203, '衣', 30, INK, 'middle', True)]
    s += [L(200, 220, 200, 258, 1.2, ZHE), L(560, 220, 560, 258, 1.2, ZHE)]
    s += [R(120, 258, 520, 40, 1.3, FADE)]
    s += [T(380, 284, '無：無緣為襤　無袂為䙃　無踦為襣', 11, FADE, 'middle')]
    s += concl(330, '衣者，以有無別之')
    s += [seal()]
    return s


def f5():
    """005 卷五：揔名—方名—大小 三阶。"""
    s, _ = title_block('方言第五　名之三階')
    rows = [(96, '揔名', '鍑・甖・桮　一類之總'), (170, '方名', '錪・鉼・錡／甀・瓮・㽈'),
            (244, '大小', '大者甀　中者瓿甊　小者瓭')]
    for (y, a, b) in rows:
        s += [R(150, y, 96, 44, 1.6), T(198, y + 30, a, 15, INK, 'middle', True)]
        s += [L(258, y + 22, 300, y + 22, 1.0)]
        s += [T(316, y + 29, b, 12, FADE, 'start')]
    for y in (148, 222):
        s += [L(198, y, 198, y + 22, 1.0, ZHE)]
    s += concl(330, '器者，以用分名，不以形分')
    s += [seal()]
    return s


def f6():
    """006 卷六：内四目 欲—情—理—老。"""
    s, _ = title_block('方言第六　内外四目')
    cells = [(92, '欲', '聳　相勸／中心不欲而人勸'), (368, '情', '慙・戰慄・怒・恚・憐'),
             (92, '理', '繹・督・分・散・滿・滅'), (368, '老', '傁・艾・公・翁・父老')]
    ys = [100, 100, 218, 218]
    for (x, top, sub), y in zip(cells, ys):
        s += [R(x, y, 254, 92, 1.4, FADE)]
        s += [T(x + 127, y + 46, top, 22, INK, 'middle', True)]
        s += [T(x + 127, y + 74, sub, 10, FADE, 'middle')]
    s += concl(340, '欲非獨在己，聾非不聞')
    s += [seal()]
    return s


def f7():
    """007 卷七：熟之四候。"""
    s, _ = title_block('方言第七　熟之四候')
    for (a, b, x, y) in [('火熟', '爛', 96, 100), ('氣熟', '糦', 368, 100),
                         ('久熟', '酋', 96, 210), ('穀熟', '酷', 368, 210)]:
        s += [R(x, y, 250, 96, 1.4, FADE)]
        s += [T(x + 60, y + 58, a, 16, INK, 'middle', True)]
        s += [T(x + 176, y + 60, b, 20, ZHE, 'middle', True)]
        s += [L(x + 118, y + 20, x + 118, y + 76, 0.9)]
    s += [T(357, 318, '熟，其通語也', 10, FADE, 'middle')]
    s += concl(336, '名者，辨候之器也')
    s += [seal()]
    return s


def f8():
    """008 卷八：名之所由三支。"""
    s, _ = title_block('方言第八　名之所由')
    s += [R(320, 96, 120, 44, 1.8), T(380, 126, '名', 22, INK, 'middle', True)]
    for (x, a, b) in ((96, '避忌', '李耳・李父'), (300, '象聲', '布穀・擊穀'), (504, '象態', '倒懸・獨舂')):
        s += [L(380, 142, x + 60, 190, 1.0, ZHE)]
        s += [R(x, 190, 120, 44, 1.4, FADE), T(x + 60, 219, a, 14, INK, 'middle', True)]
        s += [T(x + 60, 262, b, 10, FADE, 'middle')]
    s += [T(380, 300, '戴勝九名・鳩七名　一鳥一地一名', 10, FADE, 'middle')]
    s += concl(336, '名之起，或避忌，或象聲')
    s += [seal()]
    return s


def f9():
    """009 卷九：体—部—形 三阶。"""
    s, _ = title_block('方言第九　體・部・形')
    s += [R(300, 92, 160, 40, 1.8), T(380, 120, '戟　一體', 15, INK, 'middle', True)]
    s += [L(380, 132, 380, 156, 1.0, ZHE)]
    for (x, a) in ((160, '刃'), (380, '柲'), (600, '鐏')):
        s += [R(x - 50, 156, 100, 36, 1.2, FADE), T(x, 181, a, 13, INK, 'middle', True)]
    s += [L(380, 192, 380, 214, 1.0, ZHE)]
    for (x, a) in ((150, '鶴䣛'), (380, '羊頭'), (610, '雞鳴')):
        s += [T(x, 252, a, 12, FADE, 'middle')]
    s += [T(380, 224, '象形之名', 9, FADE, 'middle')]
    s += [T(380, 282, '分其部　則一器數名', 10, FADE, 'middle')]
    s += [T(380, 302, '象其形　則一名數地', 10, FADE, 'middle')]
    s += concl(340, '名器者，分其部，象其形')
    s += [seal()]
    return s


def f10():
    """010 卷十：南楚一卷，四目。"""
    s, _ = title_block('方言第十　一地成卷')
    cells = [(96, 96, '戲', '媱・愓・嬉', '潛又游也'),
             (404, 96, '不知', '誺・吂・粃', '相問不知答'),
             (96, 224, '勸', '食閻・慫恿', '與卷六聳同訓'),
             (404, 224, '代語', '以異語相易', '謂之代')]
    for (x, y, a, b, c) in cells:
        s += [R(x, y, 260, 100, 1.3, FADE)]
        s += [T(x + 130, y + 40, a, 18, INK, 'middle', True)]
        s += [T(x + 130, y + 66, b, 10, FADE, 'middle')]
        s += [T(x + 130, y + 84, c, 10, FADE, 'middle')]
    s += concl(340, '游者非行，乃戲')
    s += [seal()]
    return s


def f11():
    """011 卷十一：蝉名之网。"""
    s, _ = title_block('方言第十一　蟬名之網')
    s += [R(320, 88, 120, 40, 1.8), T(380, 116, '蟬', 20, INK, 'middle', True)]
    for (x, a, b) in ((84, '齊', '螇螰'), (268, '楚', '蟪蛄・蜩'), (472, '秦', '蛥蚗'), (576, '關東', '虭蟧')):
        s += [L(380, 128, x + 44, 168, 0.9, ZHE)]
        s += [R(x, 168, 88, 34, 1.2, FADE), T(x + 44, 191, a, 12, INK, 'middle', True)]
        s += [T(x + 44, 220, b, 9, FADE, 'middle')]
    s += [T(380, 268, '大者蟧　小者麥蚻　文者蜻蜻　黑者䗃', 10, FADE, 'middle')]
    s += [T(380, 290, '郭注：此諸蟬名多駮雜，未可詳據', 9, ZHE, 'middle')]
    s += concl(336, '名多未可盡據')
    s += [seal()]
    return s


def f12():
    """012 卷十二：互训之环。"""
    s, _ = title_block('方言第十二　互訓之環')
    for (x, y, a) in ((300, 92, '祖'), (150, 200, '搖'), (450, 200, '轉')):
        s += [R(x, y, 80, 40, 1.6), T(x + 40, y + 27, a, 16, INK, 'middle', True)]
    s += [L(340, 132, 250, 196, 1.0, ZHE)]
    s += [L(410, 132, 500, 196, 1.0, ZHE)]
    s += [L(230, 220, 400, 220, 1.0, ZHE)]
    s += [L(452, 200, 412, 134, 1.0, ZHE)]
    for (x, y) in ((250, 196), (500, 196), (400, 220), (412, 134)):
        s += [DOT(x, y, 2.4, ZHE)]
    s += [T(380, 258, '互相釋也　動搖即轉矣', 10, FADE, 'middle')]
    s += [T(380, 288, '噬：食也／憂也　一字兩訓', 10, FADE, 'middle')]
    s += concl(336, '字有兩訓，兩字互釋')
    s += [seal()]
    return s


def f13():
    """013 卷十三：转之链 鼻—初—祖—居。"""
    s, _ = title_block('方言第十三　轉之鏈')
    for (x, a) in ((96, '鼻'), (248, '初'), (400, '祖'), (552, '居')):
        s += [R(x, 130, 84, 44, 1.5), T(x + 42, 160, a, 18, INK, 'middle', True)]
    for x in (180, 332, 484):
        s += [L(x, 152, x + 68, 152, 1.2, ZHE)]
        s += [DOT(x + 68, 152, 2.2, ZHE)]
    s += [T(380, 210, '皆始之別名也　轉復訓以爲居', 10, FADE, 'middle')]
    s += [T(380, 232, '所謂代語者也', 10, ZHE, 'middle')]
    s += [T(380, 264, '曉：過也／嬴也　禔：福也／喜也', 10, FADE, 'middle')]
    s += concl(336, '轉者，非變其字，乃遷其訓')
    s += [seal()]
    return s


FIGS = {1: f1, 2: f2, 3: f3, 4: f4, 5: f5, 6: f6, 7: f7, 8: f8, 9: f9, 10: f10, 11: f11, 12: f12, 13: f13}


def build(n):
    body = frame() + FIGS[n]()
    svg = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 400" width="760" height="400">'
           + ''.join(body) + '</svg>')
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, '%03d.svg' % n)
    open(p, 'w', encoding='utf-8').write(svg)
    print('fig2', n, '->', p)


if __name__ == '__main__':
    ns = [int(a) for a in sys.argv[1:]] or sorted(FIGS)
    for n in ns:
        build(n)
