/*
Task: Department Top Scorer & Gap to Average
Using a students table with columns (id, name, department_id, marks):
*/

with rank_avg as
(
    select
    id,
    name,
    department,
    marks,
    DENSE_RANK() over (partition by department order by marks desc) as dept_rnk,
    avg(marks) over (partition by department) as avg_mark
    from Students
)

select id,name,department,marks,dept_rnk,round(avg_mark,2) as dept_avg,round(marks-avg_mark,2) as above_avg
from rank_avg
where dept_rnk = 1;