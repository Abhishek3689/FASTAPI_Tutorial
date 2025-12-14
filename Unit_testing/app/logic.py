def is_eligible_candidate(income:float,age:int,status:str):
    return income>=50000 and age>=21 and status=='employed'