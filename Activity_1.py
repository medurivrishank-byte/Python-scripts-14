def total_calc(bill_amount,tip_perc):
    '''This function will calculate the tip on a bill'''
    total=bill_amount*(1+0.01*tip_perc)
    total=round(total,2)
    print(f"Please pay ₹{total}")

total_calc(150,20)