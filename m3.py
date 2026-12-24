p = "src/game/shared/stage/player.c"
s = open(p).read()

def sub(old, new):
    global s
    assert s.count(old) == 1, "Jalankan m.py dan m2.py dulu"
    s = s.replace(old, new)

if "/* finish: normal */" in s:
    print("Sudah terpasang")
else:
    # sesudah finish tidak bisa berubah lagi
    sub("if (gRingCount < 50 || !IS_ALIVE(p) || !wasInAir",
        "if (gRingCount < 50 || !IS_ALIVE(p) || (p->moveState & MOVESTATE_GOAL_REACHED) || !wasInAir")
    # kena finish: balik normal
    sub("if (gRingCount == 0 || !IS_ALIVE(p)) {",
        "if (gRingCount == 0 || !IS_ALIVE(p) || (p->moveState & MOVESTATE_GOAL_REACHED)) { /* finish: normal */")
    open(p, "w").write(s)
    print("Mod finish terpasang")
