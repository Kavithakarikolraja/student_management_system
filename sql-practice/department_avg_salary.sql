/*
You have two tables:
• departments(dept_id, dept_name)
• employees(emp_id, emp_name, salary, dept_id)
Problem: Write a SQL query to find every department name and its average salary, including departments that currently have 0 employees 
(display 0 instead of NULL for empty departments), ordered from highest average salary to lowest.
*/

select d.department , COALESCE(AVG(e.salary), 0) AS average_salary
from department d
left join employeess e
on d.dept_id = e.dept_id
group by d.dept_name
order by average_salary desc;