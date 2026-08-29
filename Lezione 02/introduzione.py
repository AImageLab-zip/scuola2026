import builtins

def media(mylist):
    sum = 0
    i = 0
    while i < len(mylist):
        sum += mylist[i]
        i += 1

    return sum/len(mylist) 


def media(par1):
    sum = 0
    for i in range(len(par1)):  #for i in range(len(mylist)): #for i in range(0,len(mylist)):
        sum += par1[i]

    return sum/len(par1)


def media_v2(par1):
    sum = 0
    for e in par1:
        sum += e

    return sum/len(par1)


somma = sum([1, 2, 3, 4])
#sum()

t = (1, 2, 3, 4)
t2 = (5, 6, 7, 8)
t3 = (9, 10, 11, 12)
list = list(t)
list2 = builtins.list(t2)


pass
# #list = [1, 2, 3, 4, 5]
# ret = media(list)
# print(ret)







