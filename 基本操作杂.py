import itertools
import numpy as np

def get_time(t):

    sec=t%60
    minute=(t//60)%60
    hour=(t//3600)%24
    day=t//24*3600
    s='%dday_%dh_%dmin_%0.04fs'%(day,hour,minute,sec)

    return s


def reslove(Model,list,res):
    lis = []
    for i in list:
        lis.append(-res[i - 1])
    Model.add_clause(lis)
    sat = Model.solve()
    return sat

def print_state32_sbox4(res,state,ed):
    lis=[]
    for i in range(8):
        s=0
        a = get_value(res, state[4 * i])
        b = get_value(res, state[4 * i+1])
        c = get_value(res, state[4 * i+2])
        d = get_value(res, state[4 * i+3])
        s=a+2*b+4*c+8*d
        lis.append(s)
    lis=lis[::-1]
    for i in range(8):
        print('%x'%lis[i],end='')
    print(end=ed)
    return None
def print_state128_sbox4(res, state,ed):

    print_state32_sbox4(res,state[96:],'')
    # print(end=' ')
    print_state32_sbox4(res, state[64:96],'')
    # print(end=' ')
    print_state32_sbox4(res, state[32:64],'')
    # print(end=' ')
    print_state32_sbox4(res, state[:32],'')
    print(end=ed)
    return None

def cons_value(Model,list_var,value):
    len1 = len(list_var)
    len2 = len(list_var[0])

    for i in range(len1):
        for j in range(len2):
            eqc(Model,list_var[i][j],(value[i]>>j)%2)
    return None


def print_state(result,list_index):
    for i in range(4):
        value = get_value(result, list_index[i][0]) + 2*get_value(result, list_index[i][1]) + 4*get_value(result,
                    list_index[i][2]) + 8*get_value(result, list_index[i][3])
        print(value,end=',')
    print('')
    return None

def print_head_tail(res,list_state_l,list_state_r):
    print('头')
    print_state(res, list_state_l[0])
    print_state(res, list_state_r[0])
    print('尾')
    print_state(res, list_state_l[-1])
    print_state(res, list_state_r[-1])

    return None




def get_value(result,position):
    if result[position-1]>0:
        return 1
    else:
        return 0

def sat_sum(result,list):
    list=sat_flatten(list)
    s=0
    for i in list:
        value=get_value(result,i)
        s+=value
    return s



def sat_flatten(state):
    ns = list(np.array(state).flatten())
    ns = [int(i) for i in ns]
    return ns