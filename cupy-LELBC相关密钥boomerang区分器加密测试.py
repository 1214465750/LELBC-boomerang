import math
from time import time
import cupy as cp



sbox = [0xC,0xE,0x6,0xA,0x4,0xF,0x2,0x7,0x9,0x8,0x3,0xB,0x0,0xD,0x1,0x5]
sbox=cp.array(sbox)
nisbox = [12, 14, 6, 10, 4, 15, 2, 7, 9, 8, 3, 11, 0, 13, 1, 5]
nisbox = cp.array(nisbox)

def get_sbox_shuzu(a,messages):
    val = cp.sum(a * cp.array([1, 2, 4, 8]), axis=1)

    c = sbox[val]

    b=cp.zeros((messages,4), )
    for i in range(4):
        b[:,i]=((c>>i)&1)
    return b

def get_sbox(a):
    val = a[0]+2*a[1]+4*a[2]+8*a[3]

    c = sbox[val]

    b=cp.zeros(4, )
    for i in range(4):
        b[i]=((c>>i)&1)
    return b
def get_nisbox_shuzu(a,messages):
    val = cp.sum(a * [1, 2, 4, 8], axis=1)

    c = nisbox[val]

    b=cp.zeros((messages,4), )
    for i in range(4):
        b[:,i]=((c>>i)&1)
    return b
def get_nisbox(a):
    val = a[0] + 2 * a[1] + 4 * a[2] + 8 * a[3]
    c = nisbox[val]
    b = cp.zeros(4,  )
    for i in range(4):
        b[i] = (c & 1)
        c = c >> 1
    return b
def keyschedule(round,mk):
    rk=cp.zeros((round,2),dtype=cp.uint64 )
    for i in range(round):
        a=cp.empty(1,dtype=cp.uint64)

        a[0]=sbox[mk[0]&0xf]

        mk[0]=((mk[0]>>4)<<4)^a[0]

        mk[0]=mk[0]^(i<<3)

        mk=cp.roll(mk,1)

        mk[0]=((mk[0]<<15)|(mk[0]>>(64-15)))&0xffffffffffffffff
        mk[1] = ((mk[1] << 9) | (mk[1] >> (64 - 9))) & 0xffffffffffffffff
        rk[i]=mk
    return rk
def tes_boomerang(round,up_dx0,up_dx1,down_dx0,down_dx1,up_dmk,down_dmk):
    numkey=2**5
    messages=2**12
    d=0
    for i in range(numkey):
        m1_x0=cp.random.randint(0,2,(messages,32), )
        m1_x1=cp.random.randint(0,2,(messages,32), )
        m2_x0 = m1_x0 ^ up_dx0
        m2_x1 = m1_x1 ^ up_dx1

        mk1=cp.random.randint(0,2,128, )
        mk2=mk1^up_dmk
        mk3=mk1^down_dmk
        mk4=mk2^down_dmk
        rk1=keyschedule(round,mk1)
        rk2=keyschedule(round,mk2)
        rk3=keyschedule(round,mk3)
        rk4=keyschedule(round,mk4)


        c1_x0,c1_x1=enc(round,m1_x0,m1_x1,rk1,messages)
        c2_x0,c2_x1=enc(round,m2_x0,m2_x1,rk2,messages)

        c3_x0=c1_x0^down_dx0
        c3_x1=c1_x1^down_dx1
        c4_x0=c2_x0^down_dx0
        c4_x1=c2_x1^down_dx1

        m3_x0,m3_x1=dec(round,c3_x0,c3_x1,rk3,messages)
        m4_x0,m4_x1=dec(round,c4_x0,c4_x1,rk4,messages)



        a=m3_x0^m4_x0^up_dx0
        b=m3_x1^m4_x1^up_dx1

        c=(~cp.any(a, axis=1)) & (~cp.any(b, axis=1))
        d+=cp.sum(c)
    if d==0:
        print('没有一个符合要求')
    else:
        print(math.log2(d/messages/numkey))
    return None

def onedec(x0,x1,rk,messages):
    k0=rk[1]&0xffffffff
    k1=rk[1]>>32
    a = x0 ^ k0
    b = (a << 5 | a >> (32 - 5)) & 0xffffffff
    c = b ^ x1
    # sbox
    a = sbox32(a)
    c = sbox32(c)

    d = c ^ k1
    e = a ^ ((c << 5 | c >> (32 - 5)) & 0xffffffff)
    return e, d
def dec(round,x0,x1,rk,messages):
    for i in range(round-1,-1,-1):
        x1,x0=onedec(x1,x0,rk[i],messages)
    return x0,x1

def enc(round,x0,x1,rk,messages):
    for i in range(round):
        x0,x1=oneenc(x0,x1,rk[i],messages)
    return x0,x1

def NOR(a,b):
    return (a|b)^0x11111111
def NAND(a,b):
    return (a&b)^0x11111111
def AND(a,b):
    return a&b
def sbox32(x):
    x0=(x>>3)&0x11111111
    x1=(x>>2)&0x11111111
    x2=(x>>1)&0x11111111
    x3=x&0x11111111
    y0=NOR(AND(x1,x2),NOR(x3,NOR(x1,x2)))
    y1=NAND(NAND(~x0,NOR(x1,x3)),NOR(NOR(x0,x2),AND(x1,x3)))
    y2=NAND(NAND(x3,~x0),NAND(x2,NAND(x0,x1)))
    y3=NAND(AND(NAND(x0,x2),NAND(x1,x3)),NAND(x0,NOR(x1,x3)))
    y=(y0<<3)|(y1<<2)|(y2<<1)|y3
    return y
def oneenc(x0,x1,rk,messages):
    k0=rk[1]>>32
    k1=rk[1]&0xffffffff
    a=x0^k0
    b=(a<<5|a>>(32-5))&0xffffffff
    c=b^x1
    #sbox
    a=sbox32(a)
    c=sbox32(c)

    d=c^k1
    e=a^((c<<5|c>>(32-5))&0xffffffff)
    return e,d


def shift32(a,b):
    return None
def uint_to_bool(b,size):
    a=cp.zeros(size,dtype=cp.bool_ )
    for i in range(size):
        a[i]=(b>>i)&1
    return a


def tes_diff(round,inx0,inx1,outx0,outx1,dmk):
    messages = 2 ** 15
    m1_x0 = cp.random.randint(0, 2, (messages, 32),  )
    m1_x1 = cp.random.randint(0, 2, (messages, 32),  )
    m2_x0 = m1_x0 ^ inx0
    m2_x1 = m1_x1 ^ inx1

    mk1 = cp.random.randint(0, 2, 128,  )
    mk2 = mk1 ^ dmk
    rk1 = keyschedule(round, mk1)
    rk2 = keyschedule(round, mk2)

    c1_x0, c1_x1 = enc(round, m1_x0, m1_x1, rk1, messages)
    c2_x0, c2_x1 = enc(round, m2_x0, m2_x1, rk2, messages)




    m3_x0, m3_x1 = dec(round, c1_x0, c1_x1, rk1, messages)
    m4_x0, m4_x1 = dec(round, c2_x0, c2_x1, rk2, messages)


    a = m3_x0 ^ m4_x0 ^ inx0
    b = m3_x1 ^ m4_x1 ^ inx1




    c = (~cp.any(a, axis=1)) & (~cp.any(b, axis=1))
    d = cp.sum(c)
    if d == 0:
        print('没有一个符合要求')
    else:
        print(math.log2(d / messages))
    return None
def cp_to_val(a):
    s=0
    for i in range(len(a)):
        s+=a[i]*2**i
    return s



def tes_enc():
    x0=cp.zeros(20,dtype=cp.uint64 )
    x1=cp.zeros(20, dtype=cp.uint64)
    mk=cp.zeros(2,dtype=cp.uint64 )
    rk=keyschedule(16,mk)
    x0,x1=enc(16,x0,x1,rk,20)
    x0,x1=dec(16,x0,x1,rk,20)


    return None

def tes_rm(round,up_dx0,up_dx1,down_dx0,down_dx1,up_dmk,down_dmk):
    numkey = 2**8
    messages = 2 ** 26
    d = 0

    mk1 = cp.random.randint(0, 2 ** 64, 2, dtype=cp.uint64)
    for i in range(numkey):
        # print(i,i/numkey)
        m1_x0 = cp.random.randint(0, 2**32,messages ,dtype=cp.uint32 )
        m1_x1 = cp.random.randint(0, 2**32,messages ,dtype=cp.uint32  )
        m2_x0 = m1_x0 ^ up_dx0
        m2_x1 = m1_x1 ^ up_dx1


        mk2 = mk1 ^ up_dmk
        mk3 = mk1 ^ down_dmk
        mk4 = mk2 ^ down_dmk
        rk1 = keyschedule(round, mk1)
        rk2 = keyschedule(round, mk2)
        rk3 = keyschedule(round, mk3)
        rk4 = keyschedule(round, mk4)

        c1_x0, c1_x1 = enc(round, m1_x0, m1_x1, rk1, messages)
        c2_x0, c2_x1 = enc(round, m2_x0, m2_x1, rk2, messages)

        c3_x0 = c1_x0 ^ down_dx0
        c3_x1 = c1_x1 ^ down_dx1
        c4_x0 = c2_x0 ^ down_dx0
        c4_x1 = c2_x1 ^ down_dx1

        m3_x0, m3_x1 = dec(round, c3_x0, c3_x1, rk3, messages)
        m4_x0, m4_x1 = dec(round, c4_x0, c4_x1, rk4, messages)

        a = m3_x0 ^ m4_x0 ^ up_dx0
        b = m3_x1 ^ m4_x1 ^ up_dx1

        c = (a==0) & (b==0)
        d += cp.sum(c)
    if d == 0:
        print('没有一个符合要求')
    else:
        print(math.log2(d / messages / numkey))
    return None
if __name__ == '__main__':
    # round=16
    # up_dx0=uint_to_bool(0x0,32)
    # up_dx1=uint_to_bool(0x0,32)
    # down_dx0 = uint_to_bool(0x0,32)
    # down_dx1 =uint_to_bool( 0x0,32)
    # up_dmk=uint_to_bool(0x0,128)
    # down_dmk=uint_to_bool(0x0,128)
    # tes_boomerang(round,up_dx0,up_dx1,down_dx0,down_dx1,up_dmk,down_dmk)

    round = 14
    inx0 = 0x00000400
    inx1 = 0x00008000
    outx0 = 0x00000040
    outx1 = 0x00000002
    upmk = 0x00000000000000000000000000000080
    downmk = 0x00000000000000000000008000000000

    # round = 14
    # inx0 = 0x00000400
    # inx1 = 0x00008000
    # outx0 = 0x00000040
    # outx1 = 0x01000208
    # upmk = 0x00000000000000000000000000008000
    # downmk = 0x00010000000000000000000000000000

    up_mk=cp.zeros(2,dtype=cp.uint64)
    up_mk[0]=upmk&0xffffffffffffffff
    up_mk[1]=upmk>>64
    down_mk=cp.zeros(2,dtype=cp.uint64)
    down_mk[0]=downmk&0xffffffffffffffff
    down_mk[1]=downmk>>64

    t1=time()
    for i in range(16):
        print(i)
        tes_rm(round,inx0,inx1,outx0,outx1,up_mk,down_mk)
    t2=time()
    print('时间为',t2-t1)



    # inx0=0x50000002
    # inx1=0x40
    # outx0=0x0
    # outx1=0x80080
    # upmk=0x80000000000008000028000000000000
    # inx0=uint_to_bool(inx0,32)
    # inx1=uint_to_bool(inx1,32)
    # outx0=uint_to_bool(outx0,32)
    # outx1=uint_to_bool(outx1,32)
    # upmk=uint_to_bool(upmk,128)
    # tes_diff(6,inx0,inx1,outx0,outx1,upmk)

