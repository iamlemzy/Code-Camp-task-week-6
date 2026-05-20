#square(x) -> returns x2

def sqr_num(x):
    return x**2

# print(sqr_num(4))

#cube(x) -> returns
def cube_num(x):
    return x**3
# print(cube_num(3))

#average calculation
def avr_num(*args):
    if not args:
        return 0
    avr = sum(*args) / len(*args)
    return avr
setr = (23, 55, 57, 53, 43)
# print(avr_num(setr))