/*
Schema:
• courses (course_id INT, course_name VARCHAR, department VARCHAR)
• enrollments (enroll_id INT, student_id INT, course_id INT, grade INT)
Prompt: Write a PostgreSQL-compatible query to list every course in the 'Computer Science' department along with:
1. course_id
2. course_name
3. total_students (total number of enrollments—must show 0, not NULL, if nobody enrolled yet)
4. avg_grade rounded to 2 decimal places (must show 0.00 if nobody enrolled yet)
Sorting: Order by total_students descending, then course_name ascending.
*/

select c.course_id,c.course_name,
coalesce(count(e.student_id),0) as total_students,
cast(
    coalesce(avg(e.grade),0) as decimal(10,2)
) as avg_grade
from courses c
left join enrollments e
on c.course_id = e.course_id 
where c.department = 'Computer Science'
group by c.course_id,c.course_name
order by total_students desc,c.course_name 