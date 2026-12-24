p = "src/game/shared/stage/player.c"
s = open(p).read()

old = """    if (!p->mod[0]) {
        if (gRingCount < 50 || !IS_ALIVE(p)) {
            return;
        }
"""
new = """    if (!p->mod[0]) {
        /* berubah: ring >= 50, sudah di udara, lalu tekan loncat lagi */
        s32 wasInAir = p->mod[15];
        p->mod[15] = (p->moveState & MOVESTATE_IN_AIR) != 0;

        if (gRingCount < 50 || !IS_ALIVE(p) || !wasInAir || !p->mod[15] || !(p->frameInput & gPlayerControls.jump)) {
            return;
        }
"""

if "wasInAir" in s:
    print("Sudah terpasang")
else:
    assert s.count(old) == 1, "Jalankan m.py dulu"
    open(p, "w").write(s.replace(old, new))
    print("Mod 2x loncat terpasang")
