from fastapi import FastAPI, HTTPException
from models_employee import Employee
from typing import List

employees_db: List[Employee] = []

app = FastAPI()

# Get all employees
@app.get('/employees', response_model=List[Employee])
def get_employees():
    return employees_db


# Get one employee
@app.get('/employees/{emp_id}', response_model=Employee)
def get_employee(emp_id: int):
    for index, employee in enumerate(employees_db):
        if employee.id == emp_id:
            return employees_db[index]
    raise HTTPException(status_code=404, detail = 'Employee not Found')

# Add an employee
@app.post('/add_employee', response_model=Employee)
def add_employee(new_employee: Employee):
    for employee in employees_db:
        if employee.id == new_employee.id:
            raise HTTPException(status_code=400, detail ='Employee already exists')
    employees_db.append(new_employee)
    return new_employee

# Update an employee
@app.put('/update_employee/{emp_id}', response_model=Employee)
def update_employee(emp_id: int, updated_employee: Employee):
    for index, employee in enumerate(employees_db):
        if emp_id == employee.id:
            employees_db[index] = updated_employee
            return updated_employee
    raise HTTPException(status_code=404, detail='Employee not Found')

# Delete an employee
@app.delete('/delete_employee/{emp_id}')
def delete_employee(emp_id: int):
    for index, employee in enumerate(employees_db):
        if employee.id == emp_id:
            del employees_db[index]
            return {'message':'Employee deleted successfully'}
    raise HTTPException(status_code=404, detail ='Employee not found')






