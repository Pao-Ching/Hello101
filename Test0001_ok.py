#2025/08/20
#__main__ 在Python 中扮演著識別程式頂層執行環境和定義套件入口點的角色。
#pip install requests 需連外網(手機wifi Flip_7794PC)才能安裝成功
print("A journey begun.")
import os
os.environ["NO_PROXY"] = "10.198.155.9"
#import requests
import json

class Dog:
    def __init__(self, name):
        self.name = name
        self.tricks = []    # 為每一個 dog 建立空 list

    def add_trick(self, trick):
        self.tricks.append(trick)

def scope_test():
    def do_local():
        spam = "local spam"

    def do_nonlocal():
        nonlocal spam
        spam = "nonlocal spam"

    def do_global():
        global spam
        spam = "global spam"

    spam = "test spam"
    do_local()
    print("After local assignment:", spam)
    do_nonlocal()
    print("After nonlocal assignment:", spam)
    do_global()
    print("After global assignment:", spam)

scope_test()

print("In global scope:", spam)
def bCallAgent1():    
    print("Call bCallAgent1")

def bCallAgent2():    
    print("Call bCallAgent2")

if __name__ == "__main__":
    d = Dog('Fido 飛度')
    e = Dog('Buddy 巴迪')
    d.add_trick('roll over')
    e.add_trick('play dead')
    print(d.name,e.name,"can play tricks:",d.tricks,e.tricks)
    #print(d.tricks)
    #print(e.tricks)
    bCallAgent1()
    print("This code is running directly")
else:
    bCallAgent2()
    print("This code is running as a module")

var1 = __name__
print(var1,"end of the program")