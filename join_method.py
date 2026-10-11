from loguru import logger

list_of_number = ['1','2','3','56','32']

result = " ".join(list_of_number)
print(type(result))

labour_with_cost = {"Mahesh":500,"Ramesh":400,"Mithilesh":400,"Suresh":300,"Jagmohan":1000,"Rampyare":800}

result = " ".join(labour_with_cost)
print(result)


state_dept_info = [{"state":"Bihar","department":"IT"},
                   {"state":"Delhi","department":"Marketing"}]

query = """select * from(
select e.employee_name, e.state, e.zip, e.salary,d.department
from employee_tbl e
inner join department d
ON e.emp_id = d.emp_id
)a
where salary>100000 """

final_filter_condition = []
for condition in state_dept_info:
    for key,value in condition.items():
        final_filter_condition.append(f"{key}={value}")
print(final_filter_condition)      

result = " OR ".join(final_filter_condition)
result = query + " AND " + result
print(result)