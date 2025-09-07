
# ฟังก์ชั่นส่วนหัวท้าย
def headder() :
    printA()                              
    print('--------------- BMI Program ---------------')
    printA()

def printA() :
    print('-------------------------------------------')

def spce() :
    print('',)

# ฟังก์ชั่นคำนวณ
def calcYear(year) :
    currYear = 2568
    return currYear - year

def calcBmi(cm, kg) :
    cm_m = cm / 100
    bmi = kg / (cm_m ** 2)
    return bmi

def currBmi(bmi) :
    if bmi >= 1 and bmi <= 18.50:
        return 'น้ำหนักน้อยไป / (ผอมเกินไป)'
    elif bmi >= 18.50 and bmi <= 22.99:
        return 'น้ำหนักปกติ / (สมส่วน)'
    elif bmi >= 23 and bmi <= 24.99:
        return 'น้ำหนักค่อนข้างมาก / (ท้วม)'
    elif bmi >= 25 and bmi <= 29.99:
        return 'น้ำหนักมาก / (อ้วนระยะเริ่มต้น)'
    elif bmi >= 30 and bmi <= 39.99:
        return 'น้ำหนักมากเกิน / (อ้วนมาก)'
    else:
        return 'น้ำหนักมากเกินเกณฑ์ / (อ้วนระดับรุนเเรงมาก)'
    
headder()

# รับข้อมูลขาเข้า
name = input('ระบุชื่อ : ')
year = int(input('ระบุปีเกิด พ.ศ. : ')) 
cm = float(input('ระบุส่วนสูง cm. : '))
kg = float(input('ระบุน้ำหนัก kg. : '))

# กำหนดค่าข้อมูลขาเข้า
yearY = calcYear(year)
bmi = calcBmi(cm, kg)
calcB = currBmi(bmi)

# แสดงข้อมูลขาออก
printA()
spce()
print('================ ข้อมูลค่า BMI ===============')
print(f'ชื่อ: {name} / เกิดปี พ.ศ.: {year} / อายุ: {yearY} ปี')
print(f'น้ำหนัก: {kg} กิโลกรัม / ส่วนสูง: {cm} เซนติเมตร')
print(f'ผลคำนวณค่า คือ: {bmi:,.2f} BMI')
print(f'ถูกจัดอยู่ในเกณฑ์ คือ: {calcB}')
printA()
spce()