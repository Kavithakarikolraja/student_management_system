/*
Problem 2 (Pure LEFT JOIN — No Subqueries Needed!):
• Tables & Fields:
	• students: student_id, student_name, dept_id, cgpa
	• enrollments: student_id, course_id
• Prompt: List every student (student_id, student_name) who has NOT enrolled in 
any course yet, ordered by student_name ascending.
*/

select s.student_id , s.student_name
from students s
left join enrollments e
on s.student_id = e.student_id
where e.course_id is null;