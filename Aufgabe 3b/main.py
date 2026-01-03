



def fragment(size, mtu):
    mtu -= 20
    mtu -= mtu % 8
    fragments = []
    while size >= mtu:
        fragments.append(mtu)
        size -= mtu
    fragments.append(size)
    return fragments



print(fragment(3000, 2312))

