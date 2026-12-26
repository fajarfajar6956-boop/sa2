import base64, struct, zlib, shutil, subprocess

BLOB = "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"
PAL = [0, 32767, 25368, 10239, 7167, 1023, 0, 991, 959, 4991, 895, 32262, 409, 304, 14798, 2171]

P = "src/game/shared/stage/player.c"
H = "include/game/shared/stage/player.h"

# selalu mulai dari kode asli, jadi mod lama (m - m8) tidak bentrok
B = "src/game/sa2/stage/boost_effect.c"
C = "src/game/sa2/stage/player_callbacks.c"
K = "src/game/shared/stage/collision_3.c"
subprocess.check_call(["git", "checkout", "--", P, H, B, C, K])
s = open(P).read()

def sub(old, new):
    global s
    assert s.count(old) == 1, "tidak cocok: " + old
    s = s.replace(old, new)

MOD = r'''
#if (GAME == GAME_SA2) && !defined(COLLECT_RINGS_ROM)
#include "mod_sprites.h"

/* MOD Super Sonic */
static void Mod_SuperEnd(Player *p)
{
    s32 i;

    for (i = 0; i < p->modCount; i++) {
        gObjPalette[p->spriteInfoBody->s.palId * 16 + p->modIdx[i]] = p->modOrig[i];
    }
    gFlags |= FLAGS_UPDATE_SPRITE_PALETTES;

    p->modOn = 0;
    p->modCount = 0;
    /* kalau sedang pakai item kebal asli, biarkan habis sendiri */
    p->timerInvincibility = (p->itemEffect & PLAYER_ITEM_EFFECT__INVINCIBILITY) ? 1 : 0;
}

/* arah + B: langsung melesat. Biasa: ring habis 1 per detik. Super: gratis */
static void Mod_InstaBoost(Player *p)
{
    bool32 left;
    u16 dir;

    if (IS_MULTI_PLAYER || gSelectedCharacter != CHARACTER_SONIC || !IS_ALIVE(p)) {
        return;
    }

    if (p->modDash) {
        if (!p->isBoosting || (p->moveState & MOVESTATE_GOAL_REACHED)) {
            p->modDash = 0;
        } else {
            if (!p->modOn) {
                if (++p->modDashTimer >= 60) {
                    p->modDashTimer = 0;
                    if (gRingCount > 0) {
                        gRingCount--;
                    }
                }
                if (gRingCount == 0) {
                    p->modDash = 0;
                    p->isBoosting = FALSE;
                    p->boostSpeed = 0;
                    p->qSpeedGround /= 2;
                    return;
                }
            }
            left = (p->moveState & MOVESTATE_FACING_LEFT) != 0;
            if ((p->heldInput & (left ? DPAD_LEFT : DPAD_RIGHT)) && ABS(p->qSpeedGround) >= Q(5.0)
                && ABS(p->qSpeedGround) < Q(9.0)) {
                p->qSpeedGround = left ? -Q(9.0) : Q(9.0);
                if (p->moveState & MOVESTATE_IN_AIR) {
                    p->qSpeedAirX = p->qSpeedGround;
                }
            }
        }
    }

    if (p->moveState & (MOVESTATE_GOAL_REACHED | MOVESTATE_IGNORE_INPUT | MOVESTATE_IA_OVERRIDE)) {
        return;
    }
    if (p->moveState & MOVESTATE_IN_AIR) {
        s32 cs = p->charState;
        if ((cs >= CHARSTATE_GRINDING && cs <= CHARSTATE_WALLRUN_ON_WALL) || cs == CHARSTATE_LAUNCHER_IN_CART
            || cs == CHARSTATE_POLE || cs == CHARSTATE_HIT_STUNNED || cs == CHARSTATE_HIT_AIR) {
            return;
        }
    } else if (p->charState != CHARSTATE_IDLE && p->charState != CHARSTATE_WALK_A && p->charState != CHARSTATE_TURN_SLOW) {
        return;
    }
    dir = p->heldInput & (DPAD_LEFT | DPAD_RIGHT);
    if (!(p->frameInput & gPlayerControls.attack) || (dir != DPAD_LEFT && dir != DPAD_RIGHT)) {
        return;
    }
    if (!p->modOn && gRingCount == 0) {
        return;
    }

    /* B jangan ikut jadi serangan */
    p->frameInput &= ~gPlayerControls.attack;

    left = (dir == DPAD_LEFT);
    if (left) {
        p->moveState |= MOVESTATE_FACING_LEFT;
    } else {
        p->moveState &= ~MOVESTATE_FACING_LEFT;
    }
    p->qSpeedGround = left ? -Q(9.0) : Q(9.0);
    if (p->moveState & MOVESTATE_IN_AIR) {
        p->qSpeedAirX = p->qSpeedGround;
        p->qSpeedAirY = 0;
    }
    p->isBoosting = TRUE;
    p->boostSpeed = playerBoostThresholdTable[p->boostThreshold];
    p->modDash = 1;
    p->modDashTimer = 0;
    gCamera.SA2_LABEL(unk8) = 0x400;
    CreateBoostModeParticles();
    m4aSongNumStart(SE_221);
}

/* warna biru Sonic jadi emas, untuk gerakan yang tidak punya sprite khusus */
static void Mod_Gold(Player *p)
{
    u16 *pal = &gObjPalette[p->spriteInfoBody->s.palId * 16];
    s32 i, j;

    for (i = 1; i < 16; i++) {
        s32 r = pal[i] & 31;
        s32 g = (pal[i] >> 5) & 31;
        s32 b = (pal[i] >> 10) & 31;

        if (b > r + 4 && b > g + 2) {
            for (j = 0; j < p->modCount; j++) {
                if (p->modIdx[j] == i) {
                    break;
                }
            }
            if (j == p->modCount) {
                if (j >= 4) {
                    continue;
                }
                p->modIdx[j] = i;
                p->modOrig[j] = pal[i];
                p->modCount++;
            }
            r = 31;
            g = (b + 10 > 31) ? 31 : b + 10;
            pal[i] = r | (g << 5) | ((b / 6) << 10);
            gFlags |= FLAGS_UPDATE_SPRITE_PALETTES;
        }
    }
}

static void Mod_SuperSonic(Player *p)
{
    if (IS_MULTI_PLAYER || gSelectedCharacter != CHARACTER_SONIC) {
        return;
    }

    if (!p->modOn) {
        return;
    }

    if (!(p->moveState & MOVESTATE_GOAL_REACHED) && ++p->modFrames >= 60) {
        p->modFrames = 0;
        if (gRingCount > 0) {
            gRingCount--;
        }
    }

    if (gRingCount == 0 || !IS_ALIVE(p)) {
        Mod_SuperEnd(p);
        return;
    }

    p->timerInvincibility = 2;

    if (p->modPose == 0) {
        Mod_Gold(p);
    }
}

/* ubah wujud dan jurus tebasan; dipanggil sebelum gerakan diproses */
static void Mod_Input(Player *p)
{
    s32 i, tx, ty, dx, dy;
    bool32 left, shoot;

    if (IS_MULTI_PLAYER || gSelectedCharacter != CHARACTER_SONIC) {
        return;
    }
    if (p->modBossCool) {
        p->modBossCool--;
    }

    if (IS_ALIVE(p) && !(p->moveState & (MOVESTATE_GOAL_REACHED | MOVESTATE_IGNORE_INPUT))
        && (p->frameInput & gPlayerControls.jump)) {
        if (!p->modOn && (p->heldInput & DPAD_UP) && gRingCount >= 50) {
            p->modOn = 1;
            p->modFrames = 0;
            p->modCount = 0;
            if (p->moveState & MOVESTATE_IN_AIR) {
                p->frameInput &= ~gPlayerControls.jump;
            }
        } else if (p->modOn && (p->heldInput & DPAD_DOWN)) {
            Mod_SuperEnd(p);
            if (p->moveState & MOVESTATE_IN_AIR) {
                p->frameInput &= ~gPlayerControls.jump;
            }
        }
    }

    shoot = p->modOn && IS_ALIVE(p) && !(p->moveState & (MOVESTATE_GOAL_REACHED | MOVESTATE_IGNORE_INPUT))
        && (p->heldInput & gPlayerControls.trick) && (p->heldInput & gPlayerControls.attack);

    if (!shoot) {
        p->modShoot = 0;
        for (i = 0; i < 6; i++) {
            p->modShotLife[i] = 0;
        }
        return;
    }

    left = (p->moveState & MOVESTATE_FACING_LEFT) != 0;

    /* gerakkan tebasan, kejar musuh terdekat di layar */
    for (i = 0; i < 6; i++) {
        if (!p->modShotLife[i]) {
            continue;
        }
        p->modShotLife[i]--;
        p->modShotX[i] += p->modShotVX[i];
        if (gHomingTarget.squarePlayerDistance < SQUARE(300)) {
            tx = p->modTargetX;
            ty = p->modTargetY;
            dx = tx - p->modShotX[i];
            dy = ty - p->modShotY[i];
            p->modShotVX[i] = (dx > 8) ? 7 : (dx < -8) ? -7 : p->modShotVX[i];
            p->modShotY[i] += (dy > 5) ? 5 : (dy < -5) ? -5 : dy;
        }
    }

    if (p->modShoot == 0) {
        p->modShootTimer = 0;
    }
    p->modShoot = 1;

    if ((p->modShootTimer++ % 6) == 0) {
        for (i = 0; i < 6; i++) {
            if (!p->modShotLife[i]) {
                p->modShotLife[i] = 36;
                p->modShotX[i] = I(p->qWorldX) + (left ? -20 : 20);
                p->modShotY[i] = I(p->qWorldY) + (((p->modShootTimer / 6) % 3) - 1) * 14;
                p->modShotVX[i] = left ? -7 : 7;
                m4aSongNumStart(SE_262);
                break;
            }
        }
    }

    /* berhenti di tempat selama menembak */
    p->qSpeedGround = 0;
    p->qSpeedAirX = 0;
    p->qSpeedAirY = 0;
    p->isBoosting = FALSE;
    p->modDash = 0;
    p->frameInput = 0;
    p->heldInput = 0;
}

/* pilih pose; 0 = pakai sprite biasa */
static s32 Mod_GetPose(Player *p)
{
    s32 cs = p->charState;

    if (!p->modOn) {
        return 0;
    }
    if (p->modShoot) {
        return 9;
    }
    /* sampai finish: acung jempol */
    if ((p->moveState & MOVESTATE_GOAL_REACHED) && !(p->moveState & MOVESTATE_IN_AIR) && ABS(p->qSpeedGround) < Q(1.0)) {
        return 2;
    }
    if (cs == CHARSTATE_TRICK_UP) {
        return 5;
    }
    if (cs == CHARSTATE_TRICK_FORWARD || cs == CHARSTATE_SONIC_FORWARD_THRUST) {
        return 6;
    }
    if (cs == CHARSTATE_TRICK_BACKWARD) {
        return 7;
    }
    if (cs == CHARSTATE_TRICK_DOWN || cs == CHARSTATE_BOUNCE) {
        return 8;
    }
    /* tiang, pegangan, rel, dll: posisinya khusus, biarkan sprite asli */
    if ((cs >= CHARSTATE_GRINDING && cs <= CHARSTATE_WALLRUN_ON_WALL) || cs == CHARSTATE_LAUNCHER_IN_CART
        || cs == CHARSTATE_POLE || cs == CHARSTATE_HIT_STUNNED || cs == CHARSTATE_HIT_AIR) {
        return 0;
    }
    if (p->moveState & MOVESTATE_IN_AIR) {
        return 3;
    }
    if (cs == CHARSTATE_CROUCH || cs == CHARSTATE_SPIN_DASH || cs == CHARSTATE_SPIN_ATTACK) {
        return 0;
    }
    if (ABS(p->qSpeedGround) >= Q(0.25)) {
        return 4;
    }
    return (p->heldInput & DPAD_UP) ? 2 : 1;
}

/* TRUE kalau sprite biasa tidak perlu digambar */
static bool32 Mod_DrawPose(Player *p, Sprite *s)
{
    s32 pose, frame, i, t, speed, x, y;
    u32 flip, attr2;
    OamData *oam;
    Vec2_32 pos;

    if (p != &gPlayer) {
        return FALSE;
    }

    pose = Mod_GetPose(p);

    if (p->modShoot) {
        if (p->modVram == NULL) {
            p->modVram = VramMalloc(32);
        }
        p->modSlashGfx.src = sModSlash[(gStageTime >> 2) & 1];
        p->modSlashGfx.dest = p->modVram;
        p->modSlashGfx.size = sizeof(sModSlash[0]);
        ADD_TO_GRAPHICS_QUEUE(&p->modSlashGfx);

        for (i = 0; i < 6; i++) {
            x = p->modShotX[i] - gCamera.x;
            y = p->modShotY[i] - gCamera.y;
            if (p->modShotLife[i] && x > -16 && x < DISPLAY_WIDTH + 16 && y > -32 && y < DISPLAY_HEIGHT + 32) {
                oam = OamMalloc(GET_SPRITE_OAM_ORDER(s));
                if (oam != (OamData *)iwram_end) {
                    oam->all.attr0 = ((y - 32) & 0xFF) | 0x8000;
                    oam->all.attr1 = ((x - 16) & 0x1FF) | ((p->modShotVX[i] < 0) ? 0x1000 : 0) | 0xC000;
                    oam->all.attr2 = (((u32)p->modVram - (u32)OBJ_VRAM0) >> 5) | (((s->frameFlags >> 12) & 3) << 10) | (s->palId << 12);
                }
            }
        }
    }

    if (pose == 0) {
        /* keluar dari pose: muat ulang gambar dan warna asli */
        if (p->modPose != 0) {
            p->modPose = 0;
            s->prevVariant = -1;
            UpdateSpriteAnimation(s);
        }
        return FALSE;
    }

    if (p->modPose != pose) {
        p->modPose = pose;
        p->modTimer = 0;
    } else {
        p->modTimer++;
    }
    t = p->modTimer;

    switch (pose) {
        case 1: /* diam */
            frame = 0;
            break;
        case 2: /* acung jempol: sekali, lalu tahan */
            frame = ((t >> 2) < 6) ? 4 + (t >> 2) : 9;
            break;
        case 3: /* loncat */
            frame = (p->qSpeedAirY < 0) ? 10 + ((t >> 3) & 1) : 12;
            break;
        case 4: /* jalan, lari kecil, lari ngebut */
            speed = ABS(p->qSpeedGround);
            if (speed < Q(3)) {
                frame = 13 + ((t >> 3) & 1);
            } else if (speed < Q(7)) {
                frame = 15 + ((t >> 3) & 3);
            } else {
                frame = 15 + Mod(t >> 1, 6);
            }
            break;
        case 5: /* atas: pose naik dulu, lalu beraura tegak */
            frame = (t < 12) ? 10 + (t >> 2) : 23 + ((t >> 2) & 3);
            break;
        case 9: /* jurus tebasan */
            frame = 39 + ((t >> 2) & 3);
            break;
        default: /* 6..8: depan, belakang, bawah */
            frame = 23 + (pose - 5) * 4 + ((t >> 2) & 3);
            break;
    }

    p->modGfx.src = sModTiles[frame];
    p->modGfx.dest = s->graphics.dest;
    p->modGfx.size = sizeof(sModTiles[0]);
    ADD_TO_GRAPHICS_QUEUE(&p->modGfx);

    for (i = 1; i < 16; i++) {
        gObjPalette[s->palId * 16 + i] = sModPal[i];
    }
    gFlags |= FLAGS_UPDATE_SPRITE_PALETTES;

    /* gambar di sheet menghadap kanan */
    flip = (p->moveState & MOVESTATE_FACING_LEFT) ? 0x1000 : 0;
    if (GRAVITY_IS_INVERTED) {
        flip |= 0x2000;
    }

    attr2 = (((u32)s->graphics.dest - (u32)OBJ_VRAM0) >> 5) | (((s->frameFlags >> 12) & 3) << 10) | (s->palId << 12);

    /* i = 0: Sonic. i = 1, 2: bayangan saat boost, berkedip bergantian */
    for (i = 0; i < 3; i++) {
        if (i == 0) {
            x = I(p->qWorldX) - gCamera.x;
            y = I(p->qWorldY) - gCamera.y;
        } else {
            if (!p->isBoosting || ((gStageTime + i) & 1)) {
                continue;
            }
            GetPreviousPlayerPos(&pos, i * 3);
            x = I(pos.x) - gCamera.x;
            y = I(pos.y) - gCamera.y;
        }
        if (x > -32 && x < DISPLAY_WIDTH + 32 && y > -32 && y < DISPLAY_HEIGHT + 32) {
            oam = OamMalloc(GET_SPRITE_OAM_ORDER(s) + (i != 0));
            if (oam != (OamData *)iwram_end) {
                oam->all.attr0 = (y - 32) & 0xFF;
                oam->all.attr1 = ((x - 32) & 0x1FF) | flip | 0xC000;
                oam->all.attr2 = attr2;
            }
        }
    }
    return TRUE;
}
#endif
'''
ON = "#if (GAME == GAME_SA2) && !defined(COLLECT_RINGS_ROM)\n"

sub("    CallPlayerTransition(p);\n\n    if (!(p->moveState & MOVESTATE_IA_OVERRIDE)) {",
    ON + "    Mod_Input(p);\n    Mod_InstaBoost(p);\n#endif\n    CallPlayerTransition(p);\n\n    if (!(p->moveState & MOVESTATE_IA_OVERRIDE)) {")

# Super lebih cepat: kecepatan lari lebih tinggi, akselerasi 2x
sub("    p->deceleration = playerBoostPhysicsTable[boostThreshold][1];\n}",
    "    p->deceleration = playerBoostPhysicsTable[boostThreshold][1];\n" + ON +
    "    if (p->modOn) {\n        if (!p->isBoosting) {\n            p->topSpeed = Q(7.0);\n        }\n        p->acceleration *= 2;\n    }\n#endif\n}")

# Super loncat lebih tinggi
sub("    rot = p->rotation - 64;\n\n    accelX = I(COS_24_8(rot * 4) * jumpHeight);",
    ON + "    if (p->modOn) {\n        jumpHeight = jumpHeight * 9 / 8;\n    }\n#endif\n\n    rot = p->rotation - 64;\n\n    accelX = I(COS_24_8(rot * 4) * jumpHeight);")

# kode mod ditaruh sebelum fungsi gambar pemain, dideklarasikan sebelum Task_PlayerMain
sub("\nvoid Task_PlayerMain(void)\n{", "\n" + ON + "static void Mod_SuperSonic(Player *p);\nstatic void Mod_InstaBoost(Player *p);\nstatic void Mod_Input(Player *p);\nvoid DoTrickIfButtonPressed(Player *p);\n#endif\n\nvoid Task_PlayerMain(void)\n{")
sub("    sub_8023748(p);\n\n    // from boost_effect.c",
    "    sub_8023748(p);\n" + ON + "    Mod_SuperSonic(p);\n#endif\n\n    // from boost_effect.c")
sub("    p->timerInvincibility = 0;\n    p->timerSpeedup = 0;",
    "    p->timerInvincibility = 0;\n#if (GAME == GAME_SA2)\n    p->modOn = 0;\n    p->modCount = 0;\n    p->modPose = 0;\n    p->modWasInAir = 0;\n    p->modDash = 0;\n    p->modSafe = 0;\n    p->modShoot = 0;\n    p->modBossCool = 0;\n    p->modVram = NULL;\n    p->modShotLife[0] = p->modShotLife[1] = p->modShotLife[2] = 0;\n    p->modShotLife[3] = p->modShotLife[4] = p->modShotLife[5] = 0;\n#endif\n    p->timerSpeedup = 0;")
sub("\nvoid SA2_LABEL(sub_8024B10)(Player *p, PlayerSpriteInfo *inPsi)\n{",
    MOD + "\nvoid SA2_LABEL(sub_8024B10)(Player *p, PlayerSpriteInfo *inPsi)\n{")
sub("(gStageTime & 2) == 0))) {\n            DisplaySprite(s);",
    "(gStageTime & 2) == 0))) {\n" + ON + "            if (!Mod_DrawPose(p, s))\n#endif\n                DisplaySprite(s);")

sub("if (dir == TRICK_DIR_FORWARD && character == CHARACTER_SONIC) {",
    "if (dir == TRICK_DIR_FORWARD && character == CHARACTER_SONIC && !p->modOn) {")

def sub2(path, old, new):
    t = open(path).read()
    assert t.count(old) == 1, "tidak cocok: " + old
    open(path, "w").write(t.replace(old, new))

sub2(B, "if (gPlayer.isBoosting || (gPlayer.moveState & MOVESTATE_BOOST_EFFECT_ON)) {",
     "if (!gPlayer.modOn && (gPlayer.isBoosting || (gPlayer.moveState & MOVESTATE_BOOST_EFFECT_ON))) {")
sub2(C, "(gPlayer.moveState & MOVESTATE_DEAD) || (gPlayer.qSpeedAirY < Q(2.0))",
     "gPlayer.modOn || (gPlayer.moveState & MOVESTATE_DEAD) || (gPlayer.qSpeedAirY < Q(2.0))")

# R + arah bisa dipakai dari loncat biasa
sub("    s16 maxJumpSpeed = -Q(PLAYER_MAX_NOT_HELD_JUMP_FORCE);\n",
    "    s16 maxJumpSpeed = -Q(PLAYER_MAX_NOT_HELD_JUMP_FORCE);\n" + ON +
    "    if (p->character == CHARACTER_SONIC && (p->heldInput & (DPAD_UP | DPAD_DOWN | DPAD_LEFT | DPAD_RIGHT))) {\n"
    "        DoTrickIfButtonPressed(p);\n    }\n#endif\n")

# homing: semua musuh yang kelihatan di layar, ke arah mana pun
i = open(C).read()
a = i.index("    if (gPlayer.character == CHARACTER_SONIC) {", i.index("void Player_UpdateHomingPosition"))
z = i.index("    } else if (gPlayer.character == CHARACTER_CREAM) {", a)
i = i[:a] + """    if (gPlayer.character == CHARACTER_SONIC) {
        s32 scrX = I(qX) - gCamera.x;
        s32 scrY = I(qY) - gCamera.y;

        if (sqDistance < gHomingTarget.squarePlayerDistance && scrX >= 0 && scrX < DISPLAY_WIDTH && scrY >= 0
            && scrY < DISPLAY_HEIGHT) {
            gHomingTarget.squarePlayerDistance = sqDistance;
            gHomingTarget.angle = sub_8004418(-vecTargetY, -vecTargetX);
            gPlayer.modTargetX = I(qX);
            gPlayer.modTargetY = I(qY);
        }
""" + i[z:]
open(C, "w").write(i)

sub("gHomingTarget.squarePlayerDistance = SQUARE(128);", "gHomingTarget.squarePlayerDistance = SQUARE(300);")
sub("if (!IS_BOSS_STAGE(gCurrentLevel) && gHomingTarget.squarePlayerDistance < SQUARE(128)) {",
    "if (gHomingTarget.squarePlayerDistance < SQUARE(300)) {")

def sub2(path, old, new, count=1):
    t = open(path).read()
    assert t.count(old) == count, "tidak cocok: " + old
    open(path, "w").write(t.replace(old, new, 1))

t = open(C).read()
a = t.index("void Player_Sonic_HomingAttack(Player *p)\n{")
a = t.index("\n{", a) + 3
j = t.index("\n\n", a)
track = """
    /* terus arahkan ke target */
    if (gHomingTarget.squarePlayerDistance < SQUARE(300)) {
        p->qSpeedAirX = I(COS_24_8(gHomingTarget.angle) * Q(7.0));
        p->qSpeedAirY = I(SIN_24_8(gHomingTarget.angle) * Q(7.0));
    }
"""
open(C, "w").write(t[:j] + "\n" + track + t[j:])

SHOT = """
static bool32 Mod_ShotHit(s32 x, s32 y)
{
    s32 i;

    for (i = 0; i < 6; i++) {
        if (gPlayer.modShotLife[i] && ABS(gPlayer.modShotX[i] - x) < 28 && ABS(gPlayer.modShotY[i] - y) < 34) {
            return TRUE;
        }
    }
    return FALSE;
}

"""
sub2(K, "bool32 Coll_Player_Boss_Attack(Sprite *s, s32 sx, s32 sy, s16 hbIndex, Player *p)\n{", SHOT.lstrip("\n") +
     "bool32 Coll_Player_Boss_Attack(Sprite *s, s32 sx, s32 sy, s16 hbIndex, Player *p)\n{")
sub2(K, "    if (!HITBOX_IS_ACTIVE(sprPlayer->hitboxes[1])) {\n        return FALSE;\n    }\n\n    if ((HB_COLLISION(sx, sy, s->hitboxes[hbIndex].b",
     """    /* tebasan, boost, atau Super melukai bos */
    if (p == &gPlayer && !p->modBossCool) {
        if (Mod_ShotHit(sx, sy)
            || ((p->isBoosting || p->modOn) && HITBOX_IS_ACTIVE(sprPlayer->hitboxes[0])
                && HB_COLLISION(sx, sy, s->hitboxes[hbIndex].b, I(p->qWorldX), I(p->qWorldY), sprPlayer->hitboxes[0].b))) {
            p->modBossCool = 40;
            return TRUE;
        }
    }

    if (!HITBOX_IS_ACTIVE(sprPlayer->hitboxes[1])) {
        return FALSE;
    }

    if ((HB_COLLISION(sx, sy, s->hitboxes[hbIndex].b""")
t = open(K).read()
a = t.index("bool32 Coll_Player_Enemy_Attack(")
head, tail = t[:a], t[a:]
old = "    eb = TASK_DATA(gCurTask);\n"
assert tail.count(old) >= 1
tail = tail.replace(old, old + """    if (Mod_ShotHit(sx, sy)) {
        CreateDustCloud(sx, sy);
        CreateTrappedAnimal(sx, sy);
        CreateEnemyDefeatScoreAndManageLives(sx, sy);
        return TRUE;
    }
""", 1)
old = "if (player->itemEffect & PLAYER_ITEM_EFFECT__INVINCIBILITY) {"
assert tail.count(old) >= 1
tail = tail.replace(old, "if ((player->itemEffect & PLAYER_ITEM_EFFECT__INVINCIBILITY) || player->modOn || player->isBoosting) {", 1)
open(K, "w").write(head + tail)

data = zlib.decompress(base64.b64decode(BLOB))
words = struct.unpack("<%dI" % (len(data) // 4), data)
out = "static const u16 sModPal[16] = {%s};\n" % ",".join(map(str, PAL))
out += "static const u32 sModTiles[43][512] = {\n"
for f in range(43):
    out += "{%s},\n" % ",".join(hex(w) for w in words[f * 512:(f + 1) * 512])
out += "};\n"

t = open(H).read()
assert t.count("\n} Player;") == 1
FIELDS = """
    /* MOD */
    u8 modOn;
    u8 modFrames;
    u8 modCount;
    u8 modWasInAir;
    u8 modPose;
    u8 modIdx[4];
    u16 modOrig[4];
    u16 modTimer;
    u8 modDash;
    u8 modDashTimer;
    u8 modSafe;
    u8 modBossCool;
    u8 modShoot;
    u8 modShootTimer;
    u8 modShotLife[6];
    s8 modShotVX[6];
    s32 modShotX[6];
    s32 modShotY[6];
    s32 modTargetX;
    s32 modTargetY;
    void *modVram;
    GraphicsData modSlashGfx;
    GraphicsData modGfx;
} Player;"""
open(H, "w").write(t.replace("\n} Player;", FIELDS))
out += "static const u32 sModSlash[2][256] = {\n"
for f in range(2):
    out += "{%s},\n" % ",".join(hex(w) for w in words[43 * 512 + f * 256:43 * 512 + (f + 1) * 256])
out += "};\n"
open("src/game/shared/stage/mod_sprites.h", "w").write(out)
open(P, "w").write(s)
shutil.rmtree("build/gba", ignore_errors=True)
print("MOD SUPER SONIC TERPASANG")
