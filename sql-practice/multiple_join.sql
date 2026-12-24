/*
Write the query for departments (dept_id, dept_name, dept_code), courses (course_id, title, dept_id, credits), and students (student_id, name, city, dept_id):
• Select d.dept_code, d.dept_name, COUNT(DISTINCT c.course_id) AS total_courses, and COUNT(DISTINCT s.student_id) AS total_students
• Use LEFT JOIN to join both courses and students onto departments
• Group by d.dept_id, d.dept_code, d.dept_name
• Filter HAVING COUNT(DISTINCT s.student_id) >= 1
• Order by total_students DESC, d.dept_code ASC

*/

Select d.dept_code, d.dept_name, COUNT(DISTINCT c.course_id) AS total_courses,COUNT(DISTINCT s.student_id) AS total_students
from departments d
left join courses c
on d.dept_id = c.dept_id
left join students s
on d.dept_id = s.dept_id
group by d.dept_id,d.dept_name,d.dept_code
having count(distinct s.student_id) >= 1
order by total_students desc,d.dept_code asc;