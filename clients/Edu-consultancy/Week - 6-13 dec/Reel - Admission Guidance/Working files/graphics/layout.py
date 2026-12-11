from PIL import Image
def wpx(name): return Image.open(f"gfx/{name}.png").width / 2 / 1080
RIGHT = 0.965
CARD_AT = 28.53            # end card crossfades in here (take 29.03 s, 0.5 s crossfade)
def right(name, start, end, y): w = wpx(name); return (start, end, RIGHT - w / 2, y, w)
def centre(name, start, end, y): return (start, end, 0.5, y, wpx(name))
OV = {
 "logo_box": (0.0, CARD_AT, 0.895, 0.085, 0.12),
 "headline": centre("headline", 0.0, 5.05, 0.725),
 "pill1": right("pill1", 5.2, 11.0, 0.205),
 "pill2": right("pill2", 6.25, 11.0, 0.265),
 "pill3": right("pill3", 7.2, 11.0, 0.325),
 "pill4": right("pill4", 8.2, 11.0, 0.385),
 "dont_worry": centre("dont_worry", 11.0, 15.45, 0.60),
 "sub_guidance": centre("sub_guidance", 11.9, 15.45, 0.685),
 "chk1": right("chk1", 15.5, 20.95, 0.205),
 "chk2": right("chk2", 16.45, 20.95, 0.265),
 "chk3": right("chk3", 17.75, 20.95, 0.325),
 "chk4": right("chk4", 18.4, 20.95, 0.385),
 "chk5": right("chk5", 19.55, 20.95, 0.445),
 "course1": right("course1", 21.0, 23.6, 0.205),
 "course2": right("course2", 21.35, 23.6, 0.265),
 "course3": right("course3", 21.7, 23.6, 0.325),
 "course4": right("course4", 22.05, 23.6, 0.385),
 "ugpg": centre("ugpg", 21.0, 23.6, 0.64),
 "free": centre("free", 24.5, 26.0, 0.60),
 "cta": centre("cta", 26.0, CARD_AT, 0.45),
}
SUBS = [("Choosing a college this year? Stop.", 0.40, 2.75)]
