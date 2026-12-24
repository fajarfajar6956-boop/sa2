p = "src/game/shared/stage/player.c"
s = open(p).read()

def sub(old, new):
    global s
    assert s.count(old) == 1, "Jalankan m.py, m2.py, m3.py dulu"
    s = s.replace(old, new)

if "/* MOD terbang */" in s:
    print("Sudah terpasang")
else:
    # Super + lari: pakai sprite Super Sonic terbang dari Extra Boss
    cond = """    if (
#if (GAME == GAME_SA2)
        p->SA2_LABEL(unk6C) ||
#endif
        (s->graphics.anim != p->anim) || (s->variant != p->variant)) {
"""
    fly = """#if (GAME == GAME_SA2)
    /* MOD terbang */
    if (p->mod[0] && p->charState == CHARSTATE_WALK_A && ABS(p->qSpeedGround) >= Q(2)) {
        if (s->graphics.anim != SA2_ANIM_SUPER_SONIC_STOPPING_ROCKET || s->variant != 1) {
            s->graphics.anim = SA2_ANIM_SUPER_SONIC_STOPPING_ROCKET;
            s->variant = 1;
            s->prevVariant = -1;
        }
        s->animSpeed = SPRITE_ANIM_SPEED(1.0);
    } else
#endif
"""
    sub(cond, fly + cond)
    # warna sprite terbang sudah emas, jangan diwarnai ulang
    sub("    for (i = 1; i < 16; i++) {\n        s32 r = pal[i] & 31;",
        "    if (p->spriteInfoBody->s.graphics.anim == SA2_ANIM_SUPER_SONIC_STOPPING_ROCKET) {\n        return;\n    }\n    for (i = 1; i < 16; i++) {\n        s32 r = pal[i] & 31;")
    open(p, "w").write(s)
    print("Mod terbang terpasang")
