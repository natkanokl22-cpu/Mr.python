loanr = 4895000
interestRate = 5.05
roundData = 120
yearStart = 2026
monthStart = 1

payOffer = 3.34
payPerMonth = round((loanr / roundData) + payOffer, 0)


def calDay(_month, _year):
    if _month in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif _month == 2:
        if (_year % 4 == 0 and _year % 100 != 0) or (_year % 400 == 0):
            return 29
        else:
            return 28
    else:
        return 30

def calDayOfYear(_year):
    if (_year % 4 == 0 and _year % 100 != 0) or (_year % 400 == 0):
        return 366
    else:
        return 365

sum_interestPay = 0
sum_netPay = 0
sum_principlePay = 0

for i in range(120):
    if loanr <= 0:
        break
        
    dayData = calDay(monthStart, yearStart)
    interestPay = round((((loanr / 100) * interestRate) / calDayOfYear(yearStart)) * dayData, 2)
    
    actual_principle = payPerMonth
    if loanr < payPerMonth:
        actual_principle = loanr
        
    netPay = round(interestPay + actual_principle, 2)
    
    print(f"งวดที่ {i+1}: ต้นก่อนจ่าย {loanr:,.2f} | {dayData} วัน ({monthStart}/{yearStart}) | ดอกเบี้ย {interestPay:,.2f} | เงินต้นที่จ่าย {actual_principle:,.2f} | ยอดรวมเดือนนี้ {netPay:,.2f}")
    
    loanr = round(loanr - actual_principle, 2)
    sum_interestPay += interestPay
    sum_netPay += netPay
    sum_principlePay += actual_principle
    
    monthStart = monthStart + 1
    if monthStart == 13:
        monthStart = 1
        print('---' * 20)
        print(f"// สรุปยอดรวมปี {yearStart} // ดอกเบี้ยสะสม: {round(sum_interestPay, 2):,.2f} | เงินต้นสะสม: {round(sum_principlePay, 2):,.2f} | จ่ายทั้งหมด: {round(sum_netPay, 2):,.2f}")
        print('---' * 20)
        
    
        sum_interestPay = 0
        sum_netPay = 0
        sum_principlePay = 0
        yearStart = yearStart + 1