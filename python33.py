def showHeadder() :
    print('-----------------------------')
    print('----- โปรเเกรมเครื่องคิดเลข -----')
    print('-----------------------------')
    space()
    
def showMenuAndSelect() : 
    print('1. บวก')
    print('2. ลบ')
    print('3. คูณ')
    print('4. หาร')
    space()
    menu = int(input('ระบุเมนูที่ต้องการคำนวณ : '))
    printPA()
    return menu

def calculator() :
    menu = showMenuAndSelect()
    num1 = float(input('ระบุตัวเลขที่ 1 : '))    
    num2 = float(input('ระบุตัวเลขที่ 2 : ')) 
    space()
    if menu == 1 :
        print(f'{num1} + {num2} = {num1 + num2}')
    elif menu == 2 :
         print(f'{num1} - {num2} = {num1 - num2}')
    elif menu == 3 :
         print(f'{num1} * {num2} = {num1 * num2}')
    elif menu == 4 :
         print(f'{num1} / {num2} = {num1 / num2}')
    else :
        print('คุณเลือกเมนูไม่ถูกต้อง')

def printPA() :
    print('--------------------')

def space() :
    print("")
    
def loopCalculator():
    while True:
        menu = showMenuAndSelect()
        if menu == 0:
            print('ขอบคุณที่ใช้โปรแกรมเครื่องคิดเลข')
            break
        calculator(menu)
        space()

showHeadder()
space()
calculator()