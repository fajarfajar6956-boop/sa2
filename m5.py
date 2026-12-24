import base64, struct, zlib, shutil

p = "src/game/shared/stage/player.c"
s = open(p).read()
BLOB = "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"
PAL = [0, 32767, 19455, 14335, 1023, 959, 11135, 831, 767, 671, 506, 409, 276, 0, 0, 0]

def sub(old, new):
    global s
    assert s.count(old) == 1, "Jalankan m.py sampai m4.py dulu"
    s = s.replace(old, new)

if "Mod_DrawPose" in s:
    print("Sudah terpasang")
    raise SystemExit

data = zlib.decompress(base64.b64decode(BLOB))
words = struct.unpack("<%dI" % (len(data) // 4), data)
out = "static const u16 sModPal[16] = {%s};\n" % ",".join(map(str, PAL))
out += "static const u32 sModTiles[10][512] = {\n"
for f in range(10):
    out += "{%s},\n" % ",".join(hex(w) for w in words[f * 512:(f + 1) * 512])
out += "};\n"

FUNC = r'''
#if (GAME == GAME_SA2) && !defined(COLLECT_RINGS_ROM)
#include "mod_sprites.h"

/* gambar pose Super Sonic; hasil TRUE kalau sprite biasa tidak perlu digambar */
static bool32 Mod_DrawPose(Player *p, Sprite *s)
{
    s32 pose = -1;
    s32 frame, i;
    u32 flip, facesRight;
    OamData *oam;

    if (p != &gPlayer) {
        return FALSE;
    }

    if (p->mod[0]) {
        if (p->charState == CHARSTATE_IDLE && (p->heldInput & DPAD_UP)) {
            pose = 0;
        } else if (p->charState == CHARSTATE_TRICK_UP) {
            pose = 1;
        } else if (p->charState == CHARSTATE_TRICK_FORWARD) {
            pose = 2;
        } else if (p->charState == CHARSTATE_TRICK_BACKWARD) {
            pose = 3;
        } else if (p->charState == CHARSTATE_TRICK_DOWN || p->charState == CHARSTATE_BOUNCE) {
            pose = 4;
        }
    }

    if (pose < 0) {
        /* keluar dari pose: muat ulang gambar dan warna asli */
        if (p->mod[15] == 2) {
            p->mod[15] = 0;
            s->prevVariant = -1;
            UpdateSpriteAnimation(s);
        }
        return FALSE;
    }

    p->mod[15] = 2;
    frame = pose * 2 + ((gStageTime >> 2) & 1);

    p->modGfx.src = sModTiles[frame];
    p->modGfx.dest = s->graphics.dest;
    p->modGfx.size = sizeof(sModTiles[0]);
    ADD_TO_GRAPHICS_QUEUE(&p->modGfx);

    for (i = 1; i < 16; i++) {
        gObjPalette[s->palId * 16 + i] = sModPal[i];
    }
    gFlags |= FLAGS_UPDATE_SPRITE_PALETTES;

    facesRight = (pose == 1 || pose == 2 || pose == 3);
    flip = (((p->moveState & MOVESTATE_FACING_LEFT) != 0) == facesRight);
    if (pose == 3) {
        flip = !flip; /* salto belakang: menyenggol ke arah belakang */
    }

    if (s->x > -32 && s->x < DISPLAY_WIDTH + 32 && s->y > -32 && s->y < DISPLAY_HEIGHT + 32) {
        oam = OamMalloc(GET_SPRITE_OAM_ORDER(s));
        if (oam != (OamData *)iwram_end) {
            oam->all.attr0 = (s->y - 32) & 0xFF;
            oam->all.attr1 = ((s->x - 32) & 0x1FF) | (flip ? 0x1000 : 0) | 0xC000;
            oam->all.attr2 = (((u32)s->graphics.dest - (u32)OBJ_VRAM0) >> 5) | (((s->frameFlags >> 12) & 3) << 10) | (s->palId << 12);
        }
    }
    return TRUE;
}
#endif

void SA2_LABEL(sub_8024B10)(Player *p, PlayerSpriteInfo *inPsi)
{'''

sub("\nvoid SA2_LABEL(sub_8024B10)(Player *p, PlayerSpriteInfo *inPsi)\n{", FUNC)
sub("(gStageTime & 2) == 0))) {\n            DisplaySprite(s);",
    "(gStageTime & 2) == 0))) {\n#if (GAME == GAME_SA2)\n            if (!Mod_DrawPose(p, s))\n#endif\n                DisplaySprite(s);")

h = "include/game/shared/stage/player.h"
t = open(h).read()
assert t.count("u8 mod[16]; /* MOD */") == 1
open("src/game/shared/stage/mod_sprites.h", "w").write(out)
open(h, "w").write(t.replace("u8 mod[16]; /* MOD */", "u8 mod[16]; /* MOD */\n    GraphicsData modGfx;"))
open(p, "w").write(s)
shutil.rmtree("build/gba", ignore_errors=True)
print("Mod pose Super Sonic terpasang")
