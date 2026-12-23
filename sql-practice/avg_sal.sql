/*
Write the PostgreSQL query for departments (dept_id, dept_name) and employees (emp_id, emp_name, dept_id, salary):
• Include all departments (even those with 0 employees)
• Show dept_name, employee_count, and avg_salary (rounded to 2 decimal places, showing 0 instead of NULL)
• Order by avg_salary descending
*/

select d.dept_name,
coalesce(count(e.emp_id),0) as employee_count,
cast(coalesce(avg(e.salary),0) as decimal(10,2)) as avg_salary
from departments d
left join employees e
on d.dept_id = e.dept_id
group by d.dept_name
order by avg_salary desc;
