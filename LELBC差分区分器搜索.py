import numpy as np
from pysat.solvers import Cadical103
from pysat.formula import IDPool, CNF
from time import time
from sat_基本操作 import *
from 基本操作杂 import *


def sat_sbox_wt(Model, sin, w2, w3, vpool):
    sout = [vpool.id() for i in range(32)]

    for i in range(8):
        sat_onesbox_wt(Model, sin[4 * i:4 * i + 4], sout[4 * i:4 * i + 4], w2[i], w3[i])
    return sout


def sat_onesbox_wt(Model, sin, sout, w2, w3):
    x0 = sin[0]
    x1 = sin[1]
    x2 = sin[2]
    x3 = sin[3]
    y0 = sout[0]
    y1 = sout[1]
    y2 = sout[2]
    y3 = sout[3]

    #
    Model.add_clause([x1, x2, x3, -y1, -y2])
    Model.add_clause([-x0, -x1, y0, y1, y3])
    Model.add_clause([x0, x1, x3, -y0, -y1])
    Model.add_clause([-x1, -x2, y1, y2, y3])
    Model.add_clause([-w2, -w3])
    Model.add_clause([-y1, w2, w3])
    Model.add_clause([-y3, w2, w3])
    Model.add_clause([-x0, x2, x3, w3])
    Model.add_clause([x3, y3, -w2])
    Model.add_clause([-x2, y1, y3, w3])
    Model.add_clause([x0, x2, -y0, -y2, w2])
    Model.add_clause([-y0, y2, y3, w3])
    Model.add_clause([y0, -y2, y3, w3])
    Model.add_clause([-x0, -y0, y1, -y2, w3])
    Model.add_clause([x3, -y0, -y1, -y2])
    Model.add_clause([-x0, -x1, -x2, y3])
    Model.add_clause([x0, -y1, y2, -y3, -w3])
    Model.add_clause([x2, y0, -y1, -y3, -w3])
    Model.add_clause([x0, -x1, -x3, y2, -w3])
    Model.add_clause([-x1, x2, -x3, y0, -w3])
    Model.add_clause([-x0, -x2, y0, y2, -w3])
    Model.add_clause([x0, -y0, y1, -y3, w3])
    Model.add_clause([-x3, -y0, -y2, y3, -w3])
    Model.add_clause([x0, -x2, x3, w3])
    Model.add_clause([x0, x1, x2, x3, -w3])
    Model.add_clause([-x0, -x2, -y0, -y2, -w3])
    Model.add_clause([-x0, -x2, x3, -y3, -w3])
    Model.add_clause([-x1, -x3, y1, -y3, w3])
    Model.add_clause([-x3, y1, y2, y3, w3])
    Model.add_clause([-x0, x1, -x2, -x3, w3])
    Model.add_clause([-x0, x1, -y2, -y3, w3])
    Model.add_clause([x2, -y0, y1, y2, -y3, -w3])
    Model.add_clause([x0, x2, y0, -y2, w3])
    Model.add_clause([-x0, x2, y0, y2, w3])
    Model.add_clause([x0, x1, y2, -y3, w3])
    Model.add_clause([x0, x1, -x2, -x3, y0, -w3])
    Model.add_clause([-x0, x1, x2, -x3, y2, -w3])
    Model.add_clause([x0, y0, y1, -y2, -y3, -w3])
    Model.add_clause([-x0, -x3, -y0, -y1, y2, w3])
    Model.add_clause([-x2, -x3, y0, -y1, -y2, w3])
    Model.add_clause([x0, -x1, x2, y0, y2, w2])
    Model.add_clause([y0, y1, y2, y3, -w3])
    Model.add_clause([x0, -x2, y0, y2, w3])
    Model.add_clause([x0, x1, -y1, -y3, w3])
    Model.add_clause([x2, -x3, y0, -y3, -w3])
    Model.add_clause([x2, -y0, -y1, y2, w3])
    Model.add_clause([x0, x2, -y1, -y2, y3, w3])
    Model.add_clause([x1, x3, -y0, w3])
    Model.add_clause([-x1, -x2, x3, y0, y2, w3])
    Model.add_clause([x2, -x3, y2, -y3, -w3])
    Model.add_clause([x0, -x3, y0, -y3, -w3])
    Model.add_clause([x0, -x3, y2, -y3, -w3])
    Model.add_clause([-x3, y0, y2, -w3])
    Model.add_clause([x0, -x2, -y1, -y2, -y3, w3])
    Model.add_clause([-x0, x2, -y0, -y1, -y3, w3])
    Model.add_clause([x1, x2, x3, -y0, -y1, y3])
    Model.add_clause([x0, x1, x3, -y1, -y2, y3])
    Model.add_clause([-x0, -x1, x3, y1, y2, y3])
    Model.add_clause([-x1, -x2, x3, y0, y1, y3])

    return None


def onekeyschedule(Model, vpool, mk, w2, w3):
    eqc(Model, mk[0], 0)
    eqc(Model, mk[1], 0)
    eqc(Model, mk[2], 0)
    eqc(Model, mk[3], 0)
    mk = shift_l(mk, 64)
    mk0 = mk[:64].copy()
    mk0 = shift_l(mk0, 15)
    mk1 = mk[64:].copy()
    mk1 = shift_l(mk1, 9)
    mk = mk0 + mk1
    return mk


def keyschedule(Model, vpool, mk, round):
    list_rk = []
    list_k_w2 = [vpool.id() for i in range(round)]
    list_k_w3 = [vpool.id() for i in range(round)]
    for i in range(round):
        mk = onekeyschedule(Model, vpool, mk, list_k_w2[i], list_k_w3[i])
        list_rk.append(mk.copy())
    return list_rk, list_k_w2, list_k_w3


def sat_oneenc_wt(Model, x0, x1, l_w2, l_w3, r_w2, r_w3, rk, vpool):
    lsin = [vpool.id() for i in range(32)]
    for i in range(32):
        xor(Model, [x0[i], lsin[i], rk[96 + i]], 0)
    lsout = sat_sbox_wt(Model, lsin, l_w2, l_w3, vpool)
    a = shift_l(lsin, 5)
    rsin = [vpool.id() for i in range(32)]
    for i in range(32):
        xor(Model, [a[i], rsin[i], x1[i]], 0)
    rsout = sat_sbox_wt(Model, rsin, r_w2, r_w3, vpool)
    c = shift_l(rsout, 5)
    d = [vpool.id() for i in range(32)]
    for i in range(32):
        xor(Model, [c[i], d[i], lsout[i]], 0)

    z = [vpool.id() for i in range(32)]
    for i in range(32):
        xor(Model, [rsout[i], z[i], rk[64 + i]], 0)

    return d, z, lsin, lsout, rsin, rsout


def generate_uplian(Model, vpool, r1):
    list_lsin = []
    list_lsout = []
    list_rsin = []
    list_rsout = []

    x0 = [vpool.id() for i in range(32)]
    x1 = [vpool.id() for i in range(32)]

    list_x0 = [x0.copy()]
    list_x1 = [x1.copy()]
    list_l_w2 = []
    list_l_w3 = []
    list_r_w2 = []
    list_r_w3 = []

    mk = [vpool.id() for i in range(128)]
    list_rk, list_k_w2, list_k_w3 = keyschedule(Model, vpool, mk.copy(), r1)

    for i in range(r1):
        l_w2 = [vpool.id() for i in range(8)]
        l_w3 = [vpool.id() for i in range(8)]
        r_w2 = [vpool.id() for i in range(8)]
        r_w3 = [vpool.id() for i in range(8)]
        list_l_w2.append(l_w2.copy())
        list_l_w3.append(l_w3.copy())
        list_r_w2.append(r_w2.copy())
        list_r_w3.append(r_w3.copy())

        x0, x1, lsin, lsout, rsin, rsout = sat_oneenc_wt(Model, x0, x1, l_w2, l_w3, r_w2, r_w3, list_rk[i], vpool)

        list_x0.append(x0.copy())
        list_x1.append(x1.copy())

        list_lsin.append(lsin)
        list_lsout.append(lsout)

        list_rsin.append(rsin)
        list_rsout.append(rsout)

    return list_x0, list_x1, list_l_w2, list_l_w3, list_r_w2, list_r_w3, list_k_w2, list_k_w3, list_lsin, list_lsout, list_rsin, list_rsout, mk, list_rk


def generate_downlian(Model, vpool, r1, rm, r2):
    list_lsin = []
    list_lsout = []
    list_rsin = []
    list_rsout = []

    x0 = [vpool.id() for i in range(32)]
    x1 = [vpool.id() for i in range(32)]

    list_x0 = [x0.copy()]
    list_x1 = [x1.copy()]
    list_l_w2 = []
    list_l_w3 = []
    list_r_w2 = []
    list_r_w3 = []

    mk = [vpool.id() for i in range(128)]
    list_rk, list_k_w2, list_k_w3 = keyschedule(Model, vpool, mk.copy(), r1 + rm + r2)

    for i in range(r2):
        l_w2 = [vpool.id() for i in range(8)]
        l_w3 = [vpool.id() for i in range(8)]
        r_w2 = [vpool.id() for i in range(8)]
        r_w3 = [vpool.id() for i in range(8)]
        list_l_w2.append(l_w2.copy())
        list_l_w3.append(l_w3.copy())
        list_r_w2.append(r_w2.copy())
        list_r_w3.append(r_w3.copy())

        x0, x1, lsin, lsout, rsin, rsout = sat_oneenc_wt(Model, x0, x1, l_w2, l_w3, r_w2, r_w3, list_rk[r1 + rm + i],
                                                         vpool)

        list_x0.append(x0.copy())
        list_x1.append(x1.copy())
        list_lsin.append(lsin)
        list_lsout.append(lsout)

        list_rsin.append(rsin)
        list_rsout.append(rsout)

    return list_x0, list_x1, list_l_w2, list_l_w3, list_r_w2, list_r_w3, list_k_w2, list_k_w3, list_lsin, list_lsout, list_rsin, list_rsout, mk, list_rk


def cons_rm(Model, vpool, rm, upx0, upx1, downx0, downx1, uprk, downrk):
    upk0 = [[vpool.id() for i in range(8)] for i in range(rm)]
    upk1 = [[vpool.id() for i in range(8)] for i in range(rm)]
    downk0 = [[vpool.id() for i in range(8)] for i in range(rm)]
    downk1 = [[vpool.id() for i in range(8)] for i in range(rm)]
    # 约束各轮密钥差分模式
    for i in range(rm):
        k0 = uprk[i][96:]
        k1 = uprk[i][64:96]
        for j in range(8):
            Model.add_clause([-k0[4 * j], upk0[i][j]])
            Model.add_clause([-k0[4 * j + 1], upk0[i][j]])
            Model.add_clause([-k0[4 * j + 2], upk0[i][j]])
            Model.add_clause([-k0[4 * j + 3], upk0[i][j]])
            Model.add_clause([k0[4 * j], k0[4 * j + 1], k0[4 * j + 2], k0[4 * j + 3], -upk0[i][j]])
            Model.add_clause([-k1[4 * j], upk1[i][j]])
            Model.add_clause([-k1[4 * j + 1], upk1[i][j]])
            Model.add_clause([-k1[4 * j + 2], upk1[i][j]])
            Model.add_clause([-k1[4 * j + 3], upk1[i][j]])
            Model.add_clause([k1[4 * j], k1[4 * j + 1], k1[4 * j + 2], k1[4 * j + 3], -upk1[i][j]])
        k0 = downrk[i][96:]
        k1 = downrk[i][64:96]
        for j in range(8):
            Model.add_clause([-k0[4 * j], downk0[i][j]])
            Model.add_clause([-k0[4 * j + 1], downk0[i][j]])
            Model.add_clause([-k0[4 * j + 2], downk0[i][j]])
            Model.add_clause([-k0[4 * j + 3], downk0[i][j]])
            Model.add_clause([k0[4 * j], k0[4 * j + 1], k0[4 * j + 2], k0[4 * j + 3], -downk0[i][j]])
            Model.add_clause([-k1[4 * j], downk1[i][j]])
            Model.add_clause([-k1[4 * j + 1], downk1[i][j]])
            Model.add_clause([-k1[4 * j + 2], downk1[i][j]])
            Model.add_clause([-k1[4 * j + 3], downk1[i][j]])
            Model.add_clause([k1[4 * j], k1[4 * j + 1], k1[4 * j + 2], k1[4 * j + 3], -downk1[i][j]])
    # 初始差分模式
    msupx0 = [[vpool.id() for i in range(8)] for i in range(rm + 1)]
    msupx1 = [[vpool.id() for i in range(8)] for i in range(rm + 1)]
    msdownx0 = [[vpool.id() for i in range(8)] for i in range(rm + 1)]
    msdownx1 = [[vpool.id() for i in range(8)] for i in range(rm + 1)]
    msuplsbox = [[vpool.id() for i in range(8)] for i in range(rm)]
    msuprsbox = [[vpool.id() for i in range(8)] for i in range(rm)]
    msdownlsbox = [[vpool.id() for i in range(8)] for i in range(rm)]
    msdownrsbox = [[vpool.id() for i in range(8)] for i in range(rm)]
    for j in range(8):
        Model.add_clause([-upx0[4 * j], msupx0[0][j]])
        Model.add_clause([-upx0[4 * j + 1], msupx0[0][j]])
        Model.add_clause([-upx0[4 * j + 2], msupx0[0][j]])
        Model.add_clause([-upx0[4 * j + 3], msupx0[0][j]])
        Model.add_clause([upx0[4 * j], upx0[4 * j + 1], upx0[4 * j + 2], upx0[4 * j + 3], - msupx0[0][j]])
    for j in range(8):
        Model.add_clause([-upx1[4 * j], msupx1[0][j]])
        Model.add_clause([-upx1[4 * j + 1], msupx1[0][j]])
        Model.add_clause([-upx1[4 * j + 2], msupx1[0][j]])
        Model.add_clause([-upx1[4 * j + 3], msupx1[0][j]])
        Model.add_clause([upx1[4 * j], upx1[4 * j + 1], upx1[4 * j + 2], upx1[4 * j + 3], -msupx1[0][j]])

    for j in range(8):
        Model.add_clause([-downx0[4 * j], msdownx0[-1][j]])
        Model.add_clause([-downx0[4 * j + 1], msdownx0[-1][j]])
        Model.add_clause([-downx0[4 * j + 2], msdownx0[-1][j]])
        Model.add_clause([-downx0[4 * j + 3], msdownx0[-1][j]])
        Model.add_clause([downx0[4 * j], downx0[4 * j + 1], downx0[4 * j + 2], downx0[4 * j + 3], - msdownx0[-1][j]])
    for j in range(8):
        Model.add_clause([-downx1[4 * j], msdownx1[-1][j]])
        Model.add_clause([-downx1[4 * j + 1], msdownx1[-1][j]])
        Model.add_clause([-downx1[4 * j + 2], msdownx1[-1][j]])
        Model.add_clause([-downx1[4 * j + 3], msdownx1[-1][j]])
        Model.add_clause([downx1[4 * j], downx1[4 * j + 1], downx1[4 * j + 2], downx1[4 * j + 3], -msdownx1[-1][j]])
    # 各轮差分模式的传递
    for i in range(rm):
        for j in range(8):
            Or(Model, [msupx0[i][j], upk0[i][j]], msuplsbox[i][j])
            Or(Model, [msupx1[i][j], msuplsbox[i][(j - 1) % 8], msuplsbox[i][(j - 2) % 8]], msuprsbox[i][j])
            Model.add_clause([msupx1[i][j], msuplsbox[i][(j - 1) % 8], msuplsbox[i][(j - 2) % 8], -msuprsbox[i][j]])
            Or(Model, [msuprsbox[i][j], upk1[i][j]], msupx1[i + 1][j])
            Or(Model, [msuplsbox[i][j], msuprsbox[i][(j - 1) % 8], msuprsbox[i][(j - 2) % 8]], msupx0[i + 1][j])
            Model.add_clause([msuplsbox[i][j], msuprsbox[i][(j - 1) % 8], msuprsbox[i][(j - 2) % 8], -msupx0[i + 1][j]])
    for i in range(rm):
        for j in range(8):
            Or(Model, [msdownx1[i + 1][j], downk1[i][j]], msdownrsbox[i][j])
            Or(Model, [msdownx0[i + 1][j], msdownrsbox[i][(j - 1) % 8], msdownrsbox[i][(j - 2) % 8]], msdownlsbox[i][j])
            Model.add_clause(
                [msdownx0[i + 1][j], msdownrsbox[i][(j - 1) % 8], msdownrsbox[i][(j - 2) % 8], -msdownlsbox[i][j]])
            Or(Model, [downk0[i][j], msdownlsbox[i][j]], msdownx0[i][j])
            Or(Model, [msdownrsbox[i][j], msdownlsbox[i][(j - 1) % 8], msdownlsbox[i][(j - 2) % 8]], msdownx1[i][j])
            Model.add_clause(
                [msdownrsbox[i][j], msdownlsbox[i][(j - 1) % 8], msdownlsbox[i][(j - 2) % 8], -msdownx1[i][j]])

    # 约束差分模式
    for i in range(rm):
        for j in range(8):
            Model.add_clause([-msuplsbox[i][j], -msdownlsbox[i][j]])
            Model.add_clause([-msuprsbox[i][j], -msdownrsbox[i][j]])
    return msupx0, msupx1, msuplsbox, msuprsbox, upk0, upk1, msdownx0, msdownx1, msdownlsbox, msdownrsbox, downk0, downk1


def tes_rk_sat_LELBC_wt(r1, mubiaozhi_k):
    #
    Model = Cadical103()
    vpool = IDPool()

    list_up_x0, list_up_x1, list_up_l_w2, list_up_l_w3, list_up_r_w2, list_up_r_w3, list_up_k_w2, list_up_k_w3, list_up_lsin, list_up_lsout, list_up_rsin, list_up_rsout, up_mk, up_rk = generate_uplian(
        Model, vpool, r1,)



    # # cons
    # up链明文
    # a=0x00b00d00
    # b=0x1601f000
    # for i in range(32):
    #     eqc(Model,list_up_x0[0][i],(a>>i)&1)
    #     eqc(Model, list_up_x1[0][i], (b >> i) & 1)
    a=0x00000400
    b=0x00008000
    for i in range(32):
        eqc(Model,list_up_x0[1][i],(a>>i)&1)
        eqc(Model, list_up_x1[1][i], (b >> i) & 1)
    a=0x00000000000000000000000000000080
    for i in range(128):
        eqc(Model,up_rk[0][i],(a>>i)&1)

    # 约束主密钥 只有1个1
    index = [0, 1, 2, 3, 8, 9, 10, 11, 16, 17, 18, 19, 24, 25, 26, 27, 32, 33, 34, 35, 40, 41, 42, 43, 48, 49, 50, 51,
             56, 57,
             58, 59, 65, 66, 67, 68, 73, 74, 75, 76, 81, 82, 83, 84, 89, 90, 91, 92, 97, 98, 99, 100, 105, 106, 107,
             108, 113,
             114, 115, 116, 121, 122, 123, 124]
    for i in index:
        eqc(Model, up_mk[i], 0)

    index = [4, 5, 6, 7, 12, 13, 14, 15, 20, 21, 22, 23, 28, 29, 30, 31, 36, 37, 38, 39, 44, 45, 46, 47, 52, 53, 54, 55,
             60, 61, 62, 63, 64, 69, 70, 71, 72, 77, 78, 79, 80, 85, 86, 87, 88, 93, 94, 95, 96, 101, 102, 103, 104,
             109, 110, 111, 112, 117, 118, 119, 120, 125, 126, 127]
    jia_eq_1(Model, vpool, [up_mk[i] for i in index])


    w2 = sat_flatten(
        list_up_l_w2 + list_up_r_w2 )
    w3 = sat_flatten(
        list_up_l_w3 + list_up_r_w3 )
    # 加法器
    jia_le_eq_desprate(Model, w2, w3, mubiaozhi_k, vpool)
    # solve
    sat = Model.solve()
    print(sat)
    if sat == True:
        res = Model.get_model()
        # reslove(Model,list_up_x0[0]+list_up_x1[0]+list_down_x0[-1]+list_down_x1[-1]+up_mk+down_mk,res)
        # res=Model.get_model()
        print('round=', r1 )
        print(end='inx0=0x')
        print_state32_sbox4(res, list_up_x0[0])
        print()
        print(end='inx1=0x')
        print_state32_sbox4(res, list_up_x1[0])
        print()

        print(end='outx0=0x')
        print_state32_sbox4(res, list_up_x0[-1])
        print()
        print(end='outx1=0x')
        print_state32_sbox4(res, list_up_x1[-1])
        print()
        print(end='upmk = 0x')
        print_state128_sbox4(res, up_mk)
        print()
        print(end='uprk0 = 0x')
        print_state128_sbox4(res, up_rk[0])
        print('')
        print(end='downmk = 0x')
        print_state128_sbox4(res, up_mk)
        print('')
        print(end='lsin = 0x')
        print_state32_sbox4(res, list_up_lsin[0])
        print('')
        print(end='lout = 0x')
        print_state32_sbox4(res, list_up_lsout[0])
        print('')
        print(end='rsin = 0x')
        print_state32_sbox4(res, list_up_rsin[0])
        print('')
        print(end='rout = 0x')
        print_state32_sbox4(res, list_up_rsout[0])
        print('')
        print('wt')
        for i in range(7,-1,-1):
            print(get_value(res,list_up_l_w2[0][i]),end='')
        print()
        for i in range(7,-1,-1):
            print(get_value(res,list_up_l_w3[0][i]),end='')
        print()
        for i in range(7,-1,-1):
            print(get_value(res,list_up_r_w2[0][i]),end='')
        print()
        for i in range(7,-1,-1):
            print(get_value(res,list_up_r_w3[0][i]),end='')
        print()

        s = 0
        for i in w2:
            s += 2 * get_value(res, i)

        for i in w3:
            s += 3 * get_value(res, i)
        print('概率重量为', s)
        print('********************************')









    else:
        print('unsat')

    print(sat, mubiaozhi_k)
    return sat


def print_state32_sbox4(res, state):
    lis = []
    for i in range(8):
        s = 0
        a = get_value(res, state[4 * i])
        b = get_value(res, state[4 * i + 1])
        c = get_value(res, state[4 * i + 2])
        d = get_value(res, state[4 * i + 3])
        s = a + 2 * b + 4 * c + 8 * d
        lis.append(s)
    lis = lis[::-1]
    for i in range(8):
        print('%x' % lis[i], end='')

    return None


def print_state128_sbox4(res, state):
    print_state32_sbox4(res, state[96:])
    # print(end=' ')
    print_state32_sbox4(res, state[64:96])
    # print(end=' ')
    print_state32_sbox4(res, state[32:64])
    # print(end=' ')
    print_state32_sbox4(res, state[:32])
    return None


# 测试各轮的最小活跃S盒个数

def tes_boomerang_minwt(r1, rm, r2, value_k, fc):
    print('轮数', r1 + rm + r2, end=' ')
    t1 = time()
    if fc(r1, rm, r2, value_k) == True:
        value_k -= 1
        while (fc(r1, rm, r2, value_k) == True):
            value_k -= 1
        print('wt=', value_k + 1, end='')
    else:
        value_k += 1
        while (fc(r1, rm, r2, value_k) == False):
            value_k += 1
        print('wt=', value_k, end='')
    t2 = time()
    print('时间', get_time(t2 - t1))


def shift_l(lis, a):
    liss = lis[-a:] + lis[:-a]
    return liss


if __name__ == '__main__':
    # tes_boomerang_minwt(0, 2, 0, 4, tes_rk_sat_LELBC_wt)
    tes_rk_sat_LELBC_wt(1, 8)

