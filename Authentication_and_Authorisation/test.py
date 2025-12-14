emp_detail={"Abhishek":{
    "Age":35,
    "Education":"BE",
    "password":"abhi123"
},
"Nitesh":{
    "Age":30,
    "Education":"Post Graduation",
    "password":"nitesh2025"
}}

if 'Abhishek' in emp_detail:
    print("Valid")
else:
    print("Invalid Entry")
# print(emp_detail.get('Abhishek'))