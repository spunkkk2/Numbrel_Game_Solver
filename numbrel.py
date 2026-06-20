import os
import subprocess
import sys
import time
import tkinter as tk
from tkinter import END
from pathlib import Path
from tkinter import Tk, Canvas, Entry, Text, Button, PhotoImage
import easygui



OUTPUT_PATH = Path(__file__).parent
ASSETS_PATH = OUTPUT_PATH / Path(r"assets\frame0")
def relative_to_assets(path: str) -> Path:
    return ASSETS_PATH / Path(path)



n1r = ['1', '2', '3', '4', '5', '6', '7', '8', '9','0']
n2r = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0','+', '-', '/', '*']
n3r = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0','+', '-', '/', '*']
n4r = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0','+', '-', '/', '*']
n5r = ['1', '2', '3', '4', '5', '6', '7', '8', '9','0', '+', '-', '/', '*','=']
n6r = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0','+', '-', '/', '*','=']
n7r = ['1', '2', '3', '4', '5', '6', '7', '8', '9','0','=']
n8r = ['1', '2', '3', '4', '5', '6', '7', '8', '9','0']
orange = []
restart = False


def generate(math):

    def clean(equ):
        # check for 1 =
        if equ.count('=') != 1:
            return False
        # check for dublicates
        errors = ['++', '+-', '+*', '+/', '-+', '--', '-*', '-/', '*+', '*-', '**', '*/', '/+', '/-', '/*', '//', '=+',
                  '=-']
        for e in errors:
            if e in equ:
                return False

        # check for orange
        if len(orange) > 0:
            for o in orange:
                if o not in equ:
                    return False
        # check for math :
        try:
            first = str(equ).split('=')[0].replace(' ', '')
            second = str(equ).split('=')[1].replace(' ', '')
            if str(eval(first)) != second:
                return False
            else:
                return True
        except:
            return False
        return True
    def get_x_list(equ):
        for i in range(len(equ)):
            if equ[i] == 'x':
                list_number = i+1
                break
        if list_number == 1:
            return n1r
        elif list_number == 2:
            return n2r
        elif list_number == 3:
            return n3r
        elif list_number == 4:
            return n4r
        elif list_number == 5:
            return n5r
        elif list_number == 6:
            return n6r
        elif list_number == 7:
            return n7r
        elif list_number == 8:
            return n8r

    l1,l2,l3,l4,l5,l6,l7,l8 = [],[],[],[],[],[],[],[]
    #replace 1st X
    for r in get_x_list(math) :
        l1.append(math.replace('x',r,1))
    if 'x' in l1[0] :
        #replace 2nd X
        replaceables2 = get_x_list(l1[0])
        for r in replaceables2 :
            for l in l1 :
                l2.append(l.replace('x',r,1))
        # replace 3rd X
        if 'x' in l2[0]:
            replaceables = get_x_list(l2[0])
            for r in replaceables:
                for l in l2:
                    l3.append(l.replace('x', r, 1))
            #replace 4th X
            if 'x' in l3[0]:
                replaceables = get_x_list(l3[0])
                for r in replaceables:
                    for l in l3:
                        l4.append(l.replace('x', r, 1))
                #replace 5th X
                if 'x' in l4[0]:
                    replaceables = get_x_list(l4[0])
                    for r in replaceables:
                        for l in l4:
                            l5.append(l.replace('x', r, 1))
                    #replace 6th X
                    if 'x' in l5[0]:
                        replaceables = get_x_list(l5[0])
                        for r in replaceables:
                            for l in l5:
                                l6.append(l.replace('x', r, 1))
                        #replace 7th X
                        if 'x' in l6[0]:
                            replaceables = get_x_list(l6[0])
                            for r in replaceables:
                                for l in l6:
                                    l7.append(l.replace('x', r, 1))
                            if 'x' in l7[0]:
                                replaceables = get_x_list(l7[0])
                                for r in replaceables:
                                    for l in l7:
                                        l8.append(l.replace('x', r, 1))

                                temp = []
                                for i in l8:
                                    if clean(i):
                                        temp.append(i)
                                return temp


                            else:
                                temp = []
                                for i in l7:
                                    if clean(i):
                                        temp.append(i)
                                return temp
                        else:
                            temp = []
                            for i in l6:
                                if clean(i):
                                    temp.append(i)
                            return temp
                    else:
                        temp = []
                        for i in l5:
                            if clean(i):
                                temp.append(i)
                        return temp
                else:
                    temp = []
                    for i in l4:
                        if clean(i):
                            temp.append(i)
                    return temp
            else:
                temp = []
                for i in l3:
                    if clean(i):
                        temp.append(i)
                return temp
        else:
            temp = []
            for i in l2:
                if clean(i):
                    temp.append(i)
            return temp
    else:
        temp = []
        for i in l1:
            if clean(i):
                temp.append(i)
        return temp


def actions():
    math = ''
    i1,i2,i3,i4,i5,i6,i7,i8 = ee1.get(),e2.get(),e3.get(),e4.get(),e5.get(),e6.get(),e7.get(),e8.get()
    #Add / Remove Numbers in Lists
    #number1
    if n1 =='g':
        math = math + "x"
        ee1.delete(0, END)
        ee1.configure(bg="#D9D9D9")
        eimage_1.configure(file=relative_to_assets("entry_w.png"))
        try:
            n1r.remove(i1)
        except:
            pass
        try:
            n2r.remove(i1)
        except:
            pass
        try:
            n3r.remove(i1)
        except:
            pass
        try:
            n4r.remove(i1)
        except:
            pass
        try:
            n5r.remove(i1)
        except:
            pass
        try:
            n6r.remove(i1)
        except:
            pass
        try:
            n7r.remove(i1)
        except:
            pass
        try:
            n8r.remove(i1)
        except:
            pass
    elif n1 == 'o':
        math = math + "x"
        ee1.delete(0, END)
        ee1.configure(bg="#D9D9D9")
        eimage_1.configure(file=relative_to_assets("entry_w.png"))
        if i1 not in orange :
            orange.append(i1)
        try :
            n1r.remove(i1)
        except:
            pass
    elif n1 == 'm':
        math = math + i1
    else:
        ee1.delete(0, END)
        math = math + 'x'
    #number 2
    if n2 == 'g':
        math = math + "x"
        e2.delete(0, END)
        e2.configure(bg="#D9D9D9")
        eimage_2.configure(file=relative_to_assets("entry_w.png"))
        try:
            n1r.remove(i2)
        except:
            pass
        try:
            n2r.remove(i2)
        except:
            pass
        try:
            n3r.remove(i2)
        except:
            pass
        try:
            n4r.remove(i2)
        except:
            pass
        try:
            n5r.remove(i2)
        except:
            pass
        try:
            n6r.remove(i2)
        except:
            pass
        try:
            n7r.remove(i2)
        except:
            pass
        try:
            n8r.remove(i2)
        except:
            pass
    elif n2 == 'o':
        math = math + "x"
        e2.delete(0, END)
        e2.configure(bg="#D9D9D9")
        eimage_2.configure(file=relative_to_assets("entry_w.png"))
        if i2 not in orange:
            orange.append(i2)
        try:
            n2r.remove(i2)
        except:
            pass
    elif n2 == 'm':
        math = math + i2
    else:
        e2.delete(0, END)
        math = math + 'x'
    #number3
    if n3 =='g':
        math = math + "x"
        e3.delete(0, END)
        e3.configure(bg="#D9D9D9")
        eimage_3.configure(file=relative_to_assets("entry_w.png"))
        try:
            n1r.remove(i3)
        except:
            pass
        try:
            n2r.remove(i3)
        except:
            pass
        try:
            n3r.remove(i3)
        except:
            pass
        try:
            n4r.remove(i3)
        except:
            pass
        try:
            n5r.remove(i3)
        except:
            pass
        try:
            n6r.remove(i3)
        except:
            pass
        try:
            n7r.remove(i3)
        except:
            pass
        try:
            n8r.remove(i3)
        except:
            pass
    elif n3 == 'o':
        math = math + "x"
        e3.delete(0, END)
        e3.configure(bg="#D9D9D9")
        eimage_3.configure(file=relative_to_assets("entry_w.png"))
        if i3 not in orange :
            orange.append(i3)
        try :
            n3r.remove(i3)
        except:
            pass
    elif n3 == 'm':
        math = math + i3
    else:
        e3.delete(0, END)
        math = math + 'x'
    #Number4
    if n4 =='g':
        math = math + "x"
        e4.delete(0, END)
        e4.configure(bg="#D9D9D9")
        eimage_4.configure(file=relative_to_assets("entry_w.png"))
        try:
            n1r.remove(i4)
        except:
            pass
        try:
            n2r.remove(i4)
        except:
            pass
        try:
            n3r.remove(i4)
        except:
            pass
        try:
            n4r.remove(i4)
        except:
            pass
        try:
            n5r.remove(i4)
        except:
            pass
        try:
            n6r.remove(i4)
        except:
            pass
        try:
            n7r.remove(i4)
        except:
            pass
        try:
            n8r.remove(i4)
        except:
            pass
    elif n4 == 'o':
        math = math + "x"
        e4.delete(0, END)
        e4.configure(bg="#D9D9D9")
        eimage_4.configure(file=relative_to_assets("entry_w.png"))
        if i4 not in orange :
            orange.append(i4)
        try :
            n4r.remove(i4)
        except:
            pass
    elif n4 == 'm':
        math = math + i4
    else:
        e4.delete(0, END)
        math = math + 'x'
    #Number 5
    if n5 =='g':
        math = math + "x"
        e5.delete(0, END)
        e5.configure(bg="#D9D9D9")
        eimage_5.configure(file=relative_to_assets("entry_w.png"))
        try:
            n1r.remove(i5)
        except:
            pass
        try:
            n2r.remove(i5)
        except:
            pass
        try:
            n3r.remove(i5)
        except:
            pass
        try:
            n4r.remove(i5)
        except:
            pass
        try:
            n5r.remove(i5)
        except:
            pass
        try:
            n6r.remove(i5)
        except:
            pass
        try:
            n7r.remove(i5)
        except:
            pass
        try:
            n8r.remove(i5)
        except:
            pass
    elif n5 == 'o':
        math = math + "x"
        e5.delete(0, END)
        e5.configure(bg="#D9D9D9")
        eimage_5.configure(file=relative_to_assets("entry_w.png"))
        if i5 not in orange :
            orange.append(i5)
        try :
            n5r.remove(i5)
        except:
            pass
    elif n5 == 'm':
        math = math + i5
    else:
        e5.delete(0, END)
        math = math + 'x'
    #Number 6
    if n6 =='g':
        math = math + "x"
        e6.delete(0, END)
        e6.configure(bg="#D9D9D9")
        eimage_6.configure(file=relative_to_assets("entry_w.png"))
        try:
            n1r.remove(i6)
        except:
            pass
        try:
            n2r.remove(i6)
        except:
            pass
        try:
            n3r.remove(i6)
        except:
            pass
        try:
            n4r.remove(i6)
        except:
            pass
        try:
            n5r.remove(i6)
        except:
            pass
        try:
            n6r.remove(i6)
        except:
            pass
        try:
            n7r.remove(i6)
        except:
            pass
        try:
            n8r.remove(i6)
        except:
            pass
    elif n6 == 'o':
        math = math + "x"
        e6.delete(0, END)
        e6.configure(bg="#D9D9D9")
        eimage_6.configure(file=relative_to_assets("entry_w.png"))
        if i6 not in orange :
            orange.append(i6)
        try :
            n6r.remove(i6)
        except:
            pass
    elif n6 == 'm':
        math = math + i6
    else:
        e6.delete(0, END)
        math = math + 'x'

    #Number 7:
    if n7 =='g':
        math = math + "x"
        e7.delete(0, END)
        e7.configure(bg="#D9D9D9")
        eimage_7.configure(file=relative_to_assets("entry_w.png"))
        try:
            n1r.remove(i7)
        except:
            pass
        try:
            n2r.remove(i7)
        except:
            pass
        try:
            n3r.remove(i7)
        except:
            pass
        try:
            n4r.remove(i7)
        except:
            pass
        try:
            n5r.remove(i7)
        except:
            pass
        try:
            n6r.remove(i7)
        except:
            pass
        try:
            n7r.remove(i7)
        except:
            pass
        try:
            n8r.remove(i7)
        except:
            pass
    elif n7 == 'o':
        math = math + "x"
        e7.delete(0, END)
        e7.configure(bg="#D9D9D9")
        eimage_7.configure(file=relative_to_assets("entry_w.png"))
        if i7 not in orange :
            orange.append(i7)
        try :
            n7r.remove(i7)
        except:
            pass
    elif n7 == 'm':
        math = math + i7
    else:
        e7.delete(0, END)
        math = math + 'x'

    #Number 8
    if n8 =='g':
        math = math + "x"
        e8.delete(0, END)
        e8.configure(bg="#D9D9D9")
        eimage_8.configure(file=relative_to_assets("entry_w.png"))
        try :
            n1r.remove(i8)
            n2r.remove(i8)
            n3r.remove(i8)
            n4r.remove(i8)
            n5r.remove(i8)
            n6r.remove(i8)
            n7r.remove(i8)
            n8r.remove(i8)
        except:
            pass
    elif n8 == 'o':
        math = math + "x"
        e8.delete(0, END)
        e8.configure(bg="#D9D9D9")
        eimage_8.configure(file=relative_to_assets("entry_w.png"))
        if i8 not in orange :
            orange.append(i8)
        try :
            n8r.remove(i8)
        except:
            pass
    elif n8 == 'm':
        math = math + i8
    else:
        e8.delete(0, END)
        math = math + 'x'

    all_equ = generate(math)
    print("----------\nGENERATED :",str(len(all_equ)))
    for i in all_equ:
        print(i)
    if len(all_equ)>0:
        rasio = str(round(1/len(all_equ)*100, 2))+"%"
        text = 'Generated ' + str(f'{len(all_equ):,}' + " Equations -->> Success win :"+rasio)
        status.config(text=text)
        ee1.delete(0, END)
        ee1.insert(0, all_equ[0][0])
        e2.delete(0, END)
        e2.insert(0, all_equ[0][1])
        e3.delete(0, END)
        e3.insert(0, all_equ[0][2])
        e4.delete(0, END)
        e4.insert(0, all_equ[0][3])
        e5.delete(0, END)
        e5.insert(0, all_equ[0][4])
        e6.delete(0, END)
        e6.insert(0, all_equ[0][5])
        e7.delete(0, END)
        e7.insert(0, all_equ[0][6])
        e8.delete(0, END)
        e8.insert(0, all_equ[0][7])
    else:
        text = "No possible equations left !"
        status.config(text=text)





def gui_n():
    global n1, n2, n3, n4, n5, n6, n7, n8, ee1, e2, e3, e4, e5, e6, e7, e8 , status , eimage_1 , eimage_2 , eimage_3 ,eimage_4,eimage_5,eimage_6,eimage_7,eimage_8
    n1, n2, n3, n4, n5, n6, n7, n8 = 'w', 'w', 'w', 'w', 'w', 'w', 'w', 'w'
    def restart_app():
        if easygui.buttonbox('Are you sure you want to restart the game ?',choices=['Restart Game','Cancel']) == 'Restart Game' :
            window.destroy()
    def write_it_4me():
        import keyboard
        equ = ee1.get()+e2.get()+e3.get()+e4.get()+e5.get()+e6.get()+e7.get()+e8.get()
        while True:
            if keyboard.is_pressed("w"):
                for i in equ:
                    keyboard.write(i)
                    time.sleep(0.15)
                keyboard.press('enter')
                break
    window = Tk()
    window.geometry("680x309")
    window.configure(bg="#1E668E")
    window.title('Numbrel')
    canvas = Canvas(
        window,
        bg="#1E668E",
        height=309,
        width=680,
        bd=0,
        highlightthickness=0,
        relief="ridge"
    )

    # Number1
    def n1o():
        global n1
        n1 = 'o'
        ee1.configure(bg="#FF9900")
        eimage_1.configure(file=relative_to_assets("entry_o.png"))
    def n1g():
        global n1, i1
        n1 = 'g'
        ee1.configure(bg="#898988")
        eimage_1.configure(file=relative_to_assets("entry_gr.png"))
        i1 = ee1.get()
    def n1w():
        global n1
        n1 = 'w'
        ee1.configure(bg="#D9D9D9")
        eimage_1.configure(file=relative_to_assets("entry_w.png"))
    def n1m():
        global n1
        n1 = 'm'
        ee1.configure(bg="#50D322")
        eimage_1.configure(file=relative_to_assets("entry_g.png"))
    def clear():
        ee1.delete(0, END)
        e2.delete(0, END)
        e3.delete(0, END)
        e4.delete(0, END)
        e5.delete(0, END)
        e6.delete(0, END)
        e7.delete(0, END)
        e8.delete(0, END)
        ee1.configure(bg="#D9D9D9")
        eimage_1.configure(file=relative_to_assets("entry_w.png"))
        e2.configure(bg="#D9D9D9")
        eimage_2.configure(file=relative_to_assets("entry_w.png"))
        e3.configure(bg="#D9D9D9")
        eimage_3.configure(file=relative_to_assets("entry_w.png"))
        e4.configure(bg="#D9D9D9")
        eimage_4.configure(file=relative_to_assets("entry_w.png"))
        e5.configure(bg="#D9D9D9")
        eimage_5.configure(file=relative_to_assets("entry_w.png"))
        e6.configure(bg="#D9D9D9")
        eimage_6.configure(file=relative_to_assets("entry_w.png"))
        e7.configure(bg="#D9D9D9")
        eimage_7.configure(file=relative_to_assets("entry_w.png"))
        e8.configure(bg="#D9D9D9")
        eimage_8.configure(file=relative_to_assets("entry_w.png"))
    # Number2
    def n2o():
        global n2
        n2 = 'o'
        e2.configure(bg="#FF9900")
        eimage_2.configure(file=relative_to_assets("entry_o.png"))
    def n2g():
        global n2
        n2 = 'g'
        e2.configure(bg="#898988")
        eimage_2.configure(file=relative_to_assets("entry_gr.png"))
    def n2w():
        global n2
        n2 = 'w'
        e2.configure(bg="#D9D9D9")
        eimage_2.configure(file=relative_to_assets("entry_w.png"))
    def n2m():
        global n2
        n2 = 'm'
        e2.configure(bg="#50D322")
        eimage_2.configure(file=relative_to_assets("entry_g.png"))
    # Number3
    def n3o():
        global n3
        n3 = 'o'
        e3.configure(bg="#FF9900")
        eimage_3.configure(file=relative_to_assets("entry_o.png"))
    def n3g():
        global n3
        n3 = 'g'
        e3.configure(bg="#898988")
        eimage_3.configure(file=relative_to_assets("entry_gr.png"))
    def n3w():
        global n3
        n3 = 'w'
        e3.configure(bg="#D9D9D9")
        eimage_3.configure(file=relative_to_assets("entry_w.png"))
    def n3m():
        global n3
        n3 = 'm'
        e3.configure(bg="#50D322")
        eimage_3.configure(file=relative_to_assets("entry_g.png"))
    # Number4
    def n4o():
        global n4
        n4 = 'o'
        e4.configure(bg="#FF9900")
        eimage_4.configure(file=relative_to_assets("entry_o.png"))
    def n4g():
        global n4
        n4 = 'g'
        e4.configure(bg="#898988")
        eimage_4.configure(file=relative_to_assets("entry_gr.png"))
    def n4w():
        global n4
        n4 = 'w'
        e4.configure(bg="#D9D9D9")
        eimage_4.configure(file=relative_to_assets("entry_w.png"))
    def n4m():
        global n4
        n4 = 'm'
        e4.configure(bg="#50D322")
        eimage_4.configure(file=relative_to_assets("entry_g.png"))

    # Number5
    def n5o():
        global n5
        n5 = 'o'
        e5.configure(bg="#FF9900")
        eimage_5.configure(file=relative_to_assets("entry_o.png"))
    def n5g():
        global n5
        n5 = 'g'
        e5.configure(bg="#898988")
        eimage_5.configure(file=relative_to_assets("entry_gr.png"))
    def n5w():
        global n5
        n5 = 'w'
        e5.configure(bg="#D9D9D9")
        eimage_5.configure(file=relative_to_assets("entry_w.png"))
    def n5m():
        global n5
        n5 = 'm'
        e5.configure(bg="#50D322")
        eimage_5.configure(file=relative_to_assets("entry_g.png"))
    # Number6
    def n6o():
        global n6
        n6 = 'o'
        e6.configure(bg="#FF9900")
        eimage_6.configure(file=relative_to_assets("entry_o.png"))
    def n6g():
        global n6
        n6 = 'g'
        e6.configure(bg="#898988")
        eimage_6.configure(file=relative_to_assets("entry_gr.png"))
    def n6w():
        global n6
        n6 = 'w'
        e6.configure(bg="#D9D9D9")
        eimage_6.configure(file=relative_to_assets("entry_w.png"))
    def n6m():
        global n6
        n6 = 'm'
        e6.configure(bg="#50D322")
        eimage_6.configure(file=relative_to_assets("entry_g.png"))
    # Number7
    def n7o():
        global n7
        n7 = 'o'
        e7.configure(bg="#FF9900")
        eimage_7.configure(file=relative_to_assets("entry_o.png"))
    def n7g():
        global n7
        n7 = 'g'
        e7.configure(bg="#898988")
        eimage_7.configure(file=relative_to_assets("entry_gr.png"))
    def n7w():
        global n7
        n7 = 'w'
        e7.configure(bg="#D9D9D9")
        eimage_7.configure(file=relative_to_assets("entry_w.png"))
    def n7m():
        global n7
        n7 = 'm'
        e7.configure(bg="#50D322")
        eimage_7.configure(file=relative_to_assets("entry_g.png"))
    # Number8
    def n8o():
        global n8
        n8 = 'o'
        e8.configure(bg="#FF9900")
        eimage_8.configure(file=relative_to_assets("entry_o.png"))
    def n8g():
        global n8
        n8 = 'g'
        e8.configure(bg="#898988")
        eimage_8.configure(file=relative_to_assets("entry_gr.png"))
    def n8w():
        global n8
        n8 = 'w'
        e8.configure(bg="#D9D9D9")
        eimage_8.configure(file=relative_to_assets("entry_w.png"))
    def n8m():
        global n8
        n8 = 'm'
        e8.configure(bg="#50D322")
        eimage_8.configure(file=relative_to_assets("entry_g.png"))

    canvas.place(x=0, y=0)
    eimage_1 = PhotoImage(
        file=relative_to_assets("e1.png"))
    ebg_1 = canvas.create_image(
        55.0,
        50.0,
        image=eimage_1
    )
    ee1 = Entry(
        bd=0,
        bg="#D9D9D9",
        fg="#000716",
        highlightthickness=0,
        font=('Georgia 30'), justify='center'
    )
    ee1.place(
        x=33.0,
        y=21.0,
        width=44.0,
        height=56.0
    )
    ee1.insert(0, "9")
    eimage_2 = PhotoImage(
        file=relative_to_assets("e2.png"))
    ebg_2 = canvas.create_image(
        137.0,
        50.0,
        image=eimage_2
    )
    e2 = Entry(
        bd=0,
        bg="#D9D9D9",
        fg="#000716",
        highlightthickness=0,
        font=('Georgia 30'), justify='center'
    )
    e2.place(
        x=115.0,
        y=21.0,
        width=44.0,
        height=56.0
    )
    e2.insert(0, "8")
    eimage_3 = PhotoImage(
        file=relative_to_assets("e3.png"))
    ebg_3 = canvas.create_image(
        219.0,
        50.0,
        image=eimage_3
    )
    e3 = Entry(
        bd=0,
        bg="#D9D9D9",
        fg="#000716",
        highlightthickness=0,
        font=('Georgia 30'), justify='center'
    )
    e3.place(
        x=197.0,
        y=21.0,
        width=44.0,
        height=56.0
    )
    e3.insert(0, "-")

    eimage_4 = PhotoImage(
        file=relative_to_assets("e4.png"))
    ebg_4 = canvas.create_image(
        301.0,
        50.0,
        image=eimage_4
    )
    e4 = Entry(
        bd=0,
        bg="#D9D9D9",
        fg="#000716",
        highlightthickness=0,
        font=('Georgia 30'), justify='center'
    )
    e4.place(
        x=279.0,
        y=21.0,
        width=44.0,
        height=56.0
    )
    e4.insert(0, "6")
    eimage_5 = PhotoImage(
        file=relative_to_assets("e5.png"))
    ebg_5 = canvas.create_image(
        383.0,
        50.0,
        image=eimage_5
    )
    e5 = Entry(
        bd=0,
        bg="#D9D9D9",
        fg="#000716",
        highlightthickness=0,
        font=('Georgia 30'), justify='center'
    )
    e5.place(
        x=361.0,
        y=21.0,
        width=44.0,
        height=56.0
    )
    e5.insert(0, "1")

    eimage_6 = PhotoImage(
        file=relative_to_assets("e6.png"))
    ebg_6 = canvas.create_image(
        465.0,
        50.0,
        image=eimage_6
    )
    e6 = Entry(
        bd=0,
        bg="#D9D9D9",
        fg="#000716",
        highlightthickness=0,
        font=('Georgia 30'), justify='center'
    )
    e6.place(
        x=443.0,
        y=21.0,
        width=44.0,
        height=56.0
    )
    e6.insert(0, "=")

    eimage_7 = PhotoImage(
        file=relative_to_assets("e7.png"))
    ebg_7 = canvas.create_image(
        547.0,
        50.0,
        image=eimage_7
    )
    e7 = Entry(
        bd=0,
        bg="#D9D9D9",
        fg="#000716",
        highlightthickness=0,
        font=('Georgia 30'), justify='center'
    )
    e7.place(
        x=525.0,
        y=21.0,
        width=44.0,
        height=56.0
    )
    e7.insert(0, "3")
    eimage_8 = PhotoImage(
        file=relative_to_assets("e8.png"))
    ebg_8 = canvas.create_image(
        629.0,
        50.0,
        image=eimage_8
    )
    e8 = Entry(
        bd=0,
        bg="#D9D9D9",
        fg="#000716",
        highlightthickness=0,
        font=('Georgia 30'), justify='center'
    )
    e8.place(
        x=607.0,
        y=21.0,
        width=44.0,
        height=56.0
    )
    e8.insert(0, "7")

    button_image_1 = PhotoImage(
        file=relative_to_assets("button_1.png"))
    button_1 = Button(
        image=button_image_1,
        borderwidth=0,
        highlightthickness=0,
        command=n1m,
        relief="flat"
    )
    button_1.place(
        x=35.0,
        y=88.0,
        width=17.0,
        height=17.0
    )

    button_image_2 = PhotoImage(
        file=relative_to_assets("button_2.png"))
    button_2 = Button(
        image=button_image_2,
        borderwidth=0,
        highlightthickness=0,
        command=n1o,
        relief="flat"
    )
    button_2.place(
        x=59.0,
        y=88.0,
        width=17.0,
        height=17.0
    )

    button_image_3 = PhotoImage(
        file=relative_to_assets("button_3.png"))
    button_3 = Button(
        image=button_image_3,
        borderwidth=0,
        highlightthickness=0,
        command=n1w,
        relief="flat"
    )
    button_3.place(
        x=35.0,
        y=111.0,
        width=17.0,
        height=17.0
    )

    button_image_4 = PhotoImage(
        file=relative_to_assets("button_4.png"))
    button_4 = Button(
        image=button_image_4,
        borderwidth=0,
        highlightthickness=0,
        command=n1g,
        relief="flat"
    )
    button_4.place(
        x=59.0,
        y=111.0,
        width=17.0,
        height=17.0
    )

    button_image_5 = PhotoImage(
        file=relative_to_assets("button_5.png"))
    button_5 = Button(
        image=button_image_5,
        borderwidth=0,
        highlightthickness=0,
        command=n2m,
        relief="flat"
    )
    button_5.place(
        x=117.0,
        y=88.0,
        width=17.0,
        height=17.0
    )

    button_image_6 = PhotoImage(
        file=relative_to_assets("button_6.png"))
    button_6 = Button(
        image=button_image_6,
        borderwidth=0,
        highlightthickness=0,
        command=n2o,
        relief="flat"
    )
    button_6.place(
        x=141.0,
        y=88.0,
        width=17.0,
        height=17.0
    )

    button_image_7 = PhotoImage(
        file=relative_to_assets("button_7.png"))
    button_7 = Button(
        image=button_image_7,
        borderwidth=0,
        highlightthickness=0,
        command=n2w,
        relief="flat"
    )
    button_7.place(
        x=117.0,
        y=111.0,
        width=17.0,
        height=17.0
    )

    button_image_8 = PhotoImage(
        file=relative_to_assets("button_8.png"))
    button_8 = Button(
        image=button_image_8,
        borderwidth=0,
        highlightthickness=0,
        command=n2g,
        relief="flat"
    )
    button_8.place(
        x=141.0,
        y=111.0,
        width=17.0,
        height=17.0
    )

    button_image_9 = PhotoImage(
        file=relative_to_assets("button_9.png"))
    button_9 = Button(
        image=button_image_9,
        borderwidth=0,
        highlightthickness=0,
        command=n3m,
        relief="flat"
    )
    button_9.place(
        x=199.0,
        y=88.0,
        width=17.0,
        height=17.0
    )

    button_image_10 = PhotoImage(
        file=relative_to_assets("button_10.png"))
    button_10 = Button(
        image=button_image_10,
        borderwidth=0,
        highlightthickness=0,
        command=n3o,
        relief="flat"
    )
    button_10.place(
        x=223.0,
        y=88.0,
        width=17.0,
        height=17.0
    )

    button_image_11 = PhotoImage(
        file=relative_to_assets("button_11.png"))
    button_11 = Button(
        image=button_image_11,
        borderwidth=0,
        highlightthickness=0,
        command=n3w,
        relief="flat"
    )
    button_11.place(
        x=199.0,
        y=111.0,
        width=17.0,
        height=17.0
    )

    button_image_12 = PhotoImage(
        file=relative_to_assets("button_12.png"))
    button_12 = Button(
        image=button_image_12,
        borderwidth=0,
        highlightthickness=0,
        command=n3g,
        relief="flat"
    )
    button_12.place(
        x=223.0,
        y=111.0,
        width=17.0,
        height=17.0
    )

    button_image_13 = PhotoImage(
        file=relative_to_assets("button_13.png"))
    button_13 = Button(
        image=button_image_13,
        borderwidth=0,
        highlightthickness=0,
        command=n4m,
        relief="flat"
    )
    button_13.place(
        x=280.0,
        y=88.0,
        width=17.0,
        height=17.0
    )

    button_image_14 = PhotoImage(
        file=relative_to_assets("button_14.png"))
    button_14 = Button(
        image=button_image_14,
        borderwidth=0,
        highlightthickness=0,
        command=n4o,
        relief="flat"
    )
    button_14.place(
        x=304.0,
        y=88.0,
        width=17.0,
        height=17.0
    )

    button_image_15 = PhotoImage(
        file=relative_to_assets("button_15.png"))
    button_15 = Button(
        image=button_image_15,
        borderwidth=0,
        highlightthickness=0,
        command=n4w,
        relief="flat"
    )
    button_15.place(
        x=280.0,
        y=111.0,
        width=17.0,
        height=17.0
    )

    button_image_16 = PhotoImage(
        file=relative_to_assets("button_16.png"))
    button_16 = Button(
        image=button_image_16,
        borderwidth=0,
        highlightthickness=0,
        command=n4g,
        relief="flat"
    )
    button_16.place(
        x=304.0,
        y=111.0,
        width=17.0,
        height=17.0
    )

    button_image_17 = PhotoImage(
        file=relative_to_assets("button_17.png"))
    button_17 = Button(
        image=button_image_17,
        borderwidth=0,
        highlightthickness=0,
        command=n5m,
        relief="flat"
    )
    button_17.place(
        x=362.0,
        y=88.0,
        width=17.0,
        height=17.0
    )

    button_image_18 = PhotoImage(
        file=relative_to_assets("button_18.png"))
    button_18 = Button(
        image=button_image_18,
        borderwidth=0,
        highlightthickness=0,
        command=n5o,
        relief="flat"
    )
    button_18.place(
        x=386.0,
        y=88.0,
        width=17.0,
        height=17.0
    )

    button_image_19 = PhotoImage(
        file=relative_to_assets("button_19.png"))
    button_19 = Button(
        image=button_image_19,
        borderwidth=0,
        highlightthickness=0,
        command=n5w,
        relief="flat"
    )
    button_19.place(
        x=362.0,
        y=111.0,
        width=17.0,
        height=17.0
    )

    button_image_20 = PhotoImage(
        file=relative_to_assets("button_20.png"))
    button_20 = Button(
        image=button_image_20,
        borderwidth=0,
        highlightthickness=0,
        command=n5g,
        relief="flat"
    )
    button_20.place(
        x=386.0,
        y=111.0,
        width=17.0,
        height=17.0
    )

    button_image_21 = PhotoImage(
        file=relative_to_assets("button_21.png"))
    button_21 = Button(
        image=button_image_21,
        borderwidth=0,
        highlightthickness=0,
        command=n6m,
        relief="flat"
    )
    button_21.place(
        x=444.0,
        y=88.0,
        width=17.0,
        height=17.0
    )

    button_image_22 = PhotoImage(
        file=relative_to_assets("button_22.png"))
    button_22 = Button(
        image=button_image_22,
        borderwidth=0,
        highlightthickness=0,
        command=n6o,
        relief="flat"
    )
    button_22.place(
        x=468.0,
        y=88.0,
        width=17.0,
        height=17.0
    )

    button_image_23 = PhotoImage(
        file=relative_to_assets("button_23.png"))
    button_23 = Button(
        image=button_image_23,
        borderwidth=0,
        highlightthickness=0,
        command=n6w,
        relief="flat"
    )
    button_23.place(
        x=444.0,
        y=111.0,
        width=17.0,
        height=17.0
    )

    button_image_24 = PhotoImage(
        file=relative_to_assets("button_24.png"))
    button_24 = Button(
        image=button_image_24,
        borderwidth=0,
        highlightthickness=0,
        command=n6g,
        relief="flat"
    )
    button_24.place(
        x=468.0,
        y=111.0,
        width=17.0,
        height=17.0
    )

    button_image_25 = PhotoImage(
        file=relative_to_assets("button_25.png"))
    button_25 = Button(
        image=button_image_25,
        borderwidth=0,
        highlightthickness=0,
        command=n7m,
        relief="flat"
    )
    button_25.place(
        x=525.0,
        y=91.0,
        width=17.0,
        height=17.0
    )

    button_image_26 = PhotoImage(
        file=relative_to_assets("button_26.png"))
    button_26 = Button(
        image=button_image_26,
        borderwidth=0,
        highlightthickness=0,
        command=n7o,
        relief="flat"
    )
    button_26.place(
        x=549.0,
        y=91.0,
        width=17.0,
        height=17.0
    )

    button_image_27 = PhotoImage(
        file=relative_to_assets("button_27.png"))
    button_27 = Button(
        image=button_image_27,
        borderwidth=0,
        highlightthickness=0,
        command=n7w,
        relief="flat"
    )
    button_27.place(
        x=525.0,
        y=114.0,
        width=17.0,
        height=17.0
    )

    button_image_28 = PhotoImage(
        file=relative_to_assets("button_28.png"))
    button_28 = Button(
        image=button_image_28,
        borderwidth=0,
        highlightthickness=0,
        command=n7g,
        relief="flat"
    )
    button_28.place(
        x=549.0,
        y=114.0,
        width=17.0,
        height=17.0
    )

    button_image_29 = PhotoImage(
        file=relative_to_assets("button_29.png"))
    button_29 = Button(
        image=button_image_29,
        borderwidth=0,
        highlightthickness=0,
        command=n8m,
        relief="flat"
    )
    button_29.place(
        x=607.0,
        y=91.0,
        width=17.0,
        height=17.0
    )

    button_image_30 = PhotoImage(
        file=relative_to_assets("button_30.png"))
    button_30 = Button(
        image=button_image_30,
        borderwidth=0,
        highlightthickness=0,
        command=n8o,
        relief="flat"
    )
    button_30.place(
        x=631.0,
        y=91.0,
        width=17.0,
        height=17.0
    )

    button_image_31 = PhotoImage(
        file=relative_to_assets("button_31.png"))
    button_31 = Button(
        image=button_image_31,
        borderwidth=0,
        highlightthickness=0,
        command=n8w,
        relief="flat"
    )
    button_31.place(
        x=607.0,
        y=114.0,
        width=17.0,
        height=17.0
    )

    button_image_32 = PhotoImage(
        file=relative_to_assets("button_32.png"))
    button_32 = Button(
        image=button_image_32,
        borderwidth=0,
        highlightthickness=0,
        command=n8g,
        relief="flat"
    )
    button_32.place(
        x=631.0,
        y=114.0,
        width=17.0,
        height=17.0
    )

    status = tk.Label(text="", fg='#D9D9D9',background='#1E668F',justify='center', font=('Georgia 14'))
    status.place(
        x=150,
        y=140.0,
    )


    button_image_33 = PhotoImage(
        file=relative_to_assets("button_33.png"))
    button_33 = Button(
        image=button_image_33,
        borderwidth=0,
        highlightthickness=0,
        command=actions,
        relief="flat"
    )
    button_33.place(
        x=169.0,
        y=178.0,
        width=342.0,
        height=50.0
    )

    button_image_34 = PhotoImage(
        file=relative_to_assets("button_34.png"))
    button_34 = Button(
        image=button_image_34,
        borderwidth=0,
        highlightthickness=0,
        command=clear,
        relief="flat"
    )
    button_34.place(
        x=169.0,
        y=237.0,
        width=111.0,
        height=50.0
    )

    button_image_35 = PhotoImage(
        file=relative_to_assets("button_35.png"))
    button_35 = Button(
        image=button_image_35,
        borderwidth=0,
        highlightthickness=0,
        command=restart_app,
        relief="flat"
    )
    button_35.place(
        x=293.0,
        y=237.0,
        width=111.0,
        height=50.0
    )

    button_image_36 = PhotoImage(
        file=relative_to_assets("button_36.png"))
    button_36 = Button(
        image=button_image_36,
        borderwidth=0,
        highlightthickness=0,
        command=write_it_4me,
        relief="flat"
    )

    button_36.place(
        x=414.0,
        y=236.0,
        width=97.0,
        height=50.0
    )
    def always_on_top_def():
        window.attributes('-topmost', cb.get())

    cb = tk.IntVar()
    cb.set(True)
    always_on_top = tk.Checkbutton(window, text="always on top",background='#1E668F',variable=cb, onvalue=True, offvalue=False,command=always_on_top_def)
    always_on_top.place(
        x=550.0,
        y=280.0
    )
    window.attributes('-topmost', True)
    window.resizable(False, False)


    window.mainloop()


gui_n()

####gui()
if easygui.buttonbox('restart ?',choices=['YES','Exit']) == 'YES':
    subprocess.call([sys.executable, os.path.realpath(__file__)] +
                        sys.argv[1:])