def tax_calculate(amt:float):
    tax_percent=20
    tax_amt=amt*tax_percent/100
    total_amt=amt+tax_amt
    return total_amt