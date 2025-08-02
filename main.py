def print1to10(n):
    if(n>20):
        return
    print(n)

    print1to10(n+2)

print1to10(2)