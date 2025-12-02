def karakteristieke_functie(A):
    F_1x = []
    X = [1, 62, 8, 3, 10, 22, 5, 66]
    for a in A:
        if a in X:
            F_1x.append(1)
        else:
            F_1x.append(0)
    return F_1x

verzameling = [0,1,2,3,4,5,6,7,8,9]
print(karakteristieke_functie(verzameling))
