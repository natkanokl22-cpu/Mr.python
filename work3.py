income = 200000 *12
netprofit = income
tax = 0
rangetax = [0, 5, 10, 15, 20, 25, 30, 35]
cancelamount = [150000, 300000, 500000,750000,1000000,2000000,5000000]

if netprofit <= 150000:
    tax += 0
elif netprofit >= 150001 and netprofit <= 300000:
    tax = ((netprofit - cancelamount[0]) / 100) * rangetax[1]
elif netprofit >= 300001 and netprofit <= 500000:
    tax = 7500
    tax += ((netprofit - cancelamount[1]) / 100) * rangetax[2]
elif netprofit >= 500001 and netprofit <= 750000:
    tax = 7500 + 20000
    tax += ((netprofit - cancelamount[2]) / 100) * rangetax[3]
elif netprofit >= 750001 and netprofit <= 1000000:
    tax = 7500 + 20000 + 37500
    tax += ((netprofit - cancelamount[3]) / 100) * rangetax[4]
elif netprofit >= 1000001 and netprofit <= 2000000:
    tax = 7500 + 20000 + 37500 + 50000
    tax += ((netprofit - cancelamount[4]) / 100) * rangetax[5]
elif netprofit >= 2000001 and netprofit <= 5000000:
    tax = 7500 + 20000 + 37500 + 50000 + 250000
    tax += ((netprofit - cancelamount[5]) / 100) * rangetax[6]

print(tax)
