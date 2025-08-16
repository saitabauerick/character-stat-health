def dice1():
    import random
    six=random.randint(1,6)
    return six
def dice2():
    import random
    eight=random.randint(1,8)
    return eight
while True:
    character=input("name your worrior: ")
    print("their health is",dice1()*dice2())
