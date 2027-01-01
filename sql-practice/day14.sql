/*
• Table: students (student_id, student_name, department_id, marks)
• Task: Write a PostgreSQL query to return student_name, department_id, and marks for all students who scored the 2nd highest distinct marks in each department.
• Rules:
	1. If two students tie for 1st place (e.g., 98, 98, 92), the student with 92 is 2nd highest (DENSE_RANK(), not RANK() or ROW_NUMBER()).
	2. If a department only has 1 student (or everyone scored the exact same mark), that department has no 2nd highest mark and should simply not appear.

*/

with rnk_students as(
    select 
    student_name,
    department_id,
    marks,
    dense_rank() over (partition by department_id order by marks desc )as dept_rank
    from students
)

select student_name,department_id,marks
from rnk_students
where dept_rank = 2;