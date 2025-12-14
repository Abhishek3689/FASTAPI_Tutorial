def is_eligible_for_loan(income:float,age:int,status:str)->bool:
    return (income>=50000) and (age>=21) and (status=='employed')