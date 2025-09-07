# สร้างโปรแกรมเครื่องคำนวณขอลตัวเลข 2 จำนวนที่รับทางเเป้นพิมพ์ ได้เเก่ บวก ลบ คูณ หาร โดยทำเป็นเมนูให้ผู้ใช้เลือก ผู้ใ้ช้เลือกเมนูไหนให้คำนวณตามเมนูนั้นๆ แล้วแสดงผล

# แสดงชื่อโปรแกรม
# รับค่าตัวเลข 2 จำนวน
# แสดงเมนูให้ผู้ใช้เลือก
# การคำนวณตามเมนูที่ผู้ใช้เลือก
# การแสดงผลลัพธ์ที่ได้จากการคำนวณ

def showHeadder() :
    print('----------------------')
    print('       เครื่องคิดเลข ')
    print('----------------------')
def showMenuAndSelect() : 
    print('1. บวก')
    print('2. ลบ')
    print('3. คูณ')
    print('4. หาร')
    menu = int(input('ระบุเมนูที่ต้องการคำนวณ : '))
    print('--------------------')
    return menu
def calculator() :
    menu = showMenuAndSelect()
    num1 = float(input('ระบุตัวเลขที่ 1 : '))    
    num2 = float(input('ระบุตัวเลขที่ 2 : ')) 
    print('--------------------')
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
    print('---------------------')
showHeadder()
calculator()