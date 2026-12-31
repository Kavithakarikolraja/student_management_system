/*
• Table: students_student (columns: name, department_id, marks)
• Goal: Return the name, department_id, marks, and dept_rank for only the top 2 students in each department (dept_rank <= 2), 
handling ties without gaps using DENSE_RANK().
*/

with ranked_students as(
    select 
    name,
    department_id,
    marks,
    dense_rank() over(partition by departemnt_id  order by marks desc) as dept_rank
    from students_student
)
select name,department_id,marks,dept_rank
from ranked_students
where dept_rank <= 2;