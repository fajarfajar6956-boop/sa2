p = "src/game/shared/stage/player.c"
s = open(p).read()

MOD = r'''
#if (GAME == GAME_SA2)
/* MOD: Super Sonic. mod[0]=aktif [1]=hitung frame [2]=jumlah warna
 * mod[3..6]=nomor warna, mod[7..14]=warna asli */
static void Mod_SuperEnd(Player *p)
{
    u16 *pal = &gObjPalette[p->spriteInfoBody->s.palId * 16];
    s32 i;

    for (i = 0; i < p->mod[2]; i++) {
        pal[p->mod[3 + i]] = p->mod[7 + i * 2] | (p->mod[8 + i * 2] << 8);
    }
    gFlags |= FLAGS_UPDATE_SPRITE_PALETTES;

    p->mod[0] = 0;
    p->mod[2] = 0;
    p->itemEffect &= ~PLAYER_ITEM_EFFECT__INVINCIBILITY;
    p->timerInvincibility = 0;

    if (IS_ALIVE(p)) {
        if (p->itemEffect & PLAYER_ITEM_EFFECT__SHIELD_NORMAL) {
            CreateItemTask_Shield_Normal(gPlayer.playerID);
        } else if (p->itemEffect & PLAYER_ITEM_EFFECT__SHIELD_MAGNETIC) {
            CreateItemTask_Shield_Magnetic(gPlayer.playerID);
        }

        if (gMPlayTable[0].info->songHeader == gSongTable[MUS_INVINCIBILITY].header) {
            m4aSongNumStartOrContinue(gLevelSongs[gCurrentLevel]);
        }
    }
}

static void Mod_SuperSonic(Player *p)
{
    u16 *pal;
    s32 i, j;

    if (IS_MULTI_PLAYER || gSelectedCharacter != CHARACTER_SONIC) {
        return;
    }

    if (!p->mod[0]) {
        if (gRingCount < 50 || !IS_ALIVE(p)) {
            return;
        }
        p->mod[0] = 1;
        p->mod[1] = 0;
        p->mod[2] = 0;
    }

    if (++p->mod[1] >= 60) {
        p->mod[1] = 0;
        if (gRingCount > 0) {
            gRingCount--;
        }
    }

    if (gRingCount == 0 || !IS_ALIVE(p)) {
        Mod_SuperEnd(p);
        return;
    }

    p->itemEffect |= PLAYER_ITEM_EFFECT__INVINCIBILITY;
    p->timerInvincibility = 2;

    /* ubah warna biru jadi emas */
    pal = &gObjPalette[p->spriteInfoBody->s.palId * 16];
    for (i = 1; i < 16; i++) {
        s32 r = pal[i] & 31;
        s32 g = (pal[i] >> 5) & 31;
        s32 b = (pal[i] >> 10) & 31;

        if (b > r + 4 && b > g + 2) {
            for (j = 0; j < p->mod[2]; j++) {
                if (p->mod[3 + j] == i) {
                    break;
                }
            }
            if (j == p->mod[2]) {
                if (j >= 4) {
                    continue;
                }
                p->mod[3 + j] = i;
                p->mod[7 + j * 2] = pal[i] & 0xFF;
                p->mod[8 + j * 2] = pal[i] >> 8;
                p->mod[2]++;
            }
            r = b + 6;
            if (r > 31) {
                r = 31;
            }
            g = b * 3 / 4 + 4;
            if (g > 31) {
                g = 31;
            }
            b = b / 6;
            pal[i] = r | (g << 5) | (b << 10);
            gFlags |= FLAGS_UPDATE_SPRITE_PALETTES;
        }
    }
}
#endif

void Task_PlayerMain(void)
{'''

def sub(old, new):
    global s
    assert s.count(old) == 1, "tidak cocok: " + old
    s = s.replace(old, new)

if "Mod_SuperSonic" in s:
    print("Mod sudah terpasang")
else:
    sub("\nvoid Task_PlayerMain(void)\n{", MOD)
    sub("    sub_8023748(p);\n\n    // from boost_effect.c",
        "    sub_8023748(p);\n#if (GAME == GAME_SA2)\n    Mod_SuperSonic(p);\n#endif\n\n    // from boost_effect.c")
    sub("    p->timerInvincibility = 0;\n    p->timerSpeedup = 0;",
        "    p->timerInvincibility = 0;\n#if (GAME == GAME_SA2)\n    p->mod[0] = 0;\n    p->mod[2] = 0;\n#endif\n    p->timerSpeedup = 0;")
    open(p, "w").write(s)
    h = "include/game/shared/stage/player.h"
    t = open(h).read()
    assert t.count("\n} Player;") == 1
    open(h, "w").write(t.replace("\n} Player;", "\n    u8 mod[16]; /* MOD */\n} Player;"))
    import shutil
    shutil.rmtree("build/gba", ignore_errors=True)
    print("Mod terpasang")
