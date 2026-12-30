/*
Problem 1 (Single-Row Scalar Subquery):
• Tables & Fields:
	• students: student_id, student_name, dept_id, cgpa
• Prompt: Write a SQL query using a subquery to list student_id, student_name, and cgpa 
for all students whose cgpa is strictly greater than the overall average cgpa of all students, 
ordered by cgpa descending and student_name ascending.
*/

;select student_id,student_name,cgpa
from students
where cgpa > (select avg(cgpa) from Students)
order by cgpa desc,student_name


/*
Problem 2 (Multi-Row Subquery with IN):
• Tables & Fields:
	• students: student_id, student_name, dept_id, cgpa
	• departments: dept_id, dept_name
• Prompt: Write a SQL query using a subquery with IN to find the top-scoring student(s) 
in EACH department (including ties), displaying dept_name, student_id, student_name, and cgpa, 
ordered by dept_name ascending and student_name ascending.
*/

select d.dept_name,s.student_id,s.student_name,s.cgpa
from students s
left join departments d
on s.dept_id = d.dept_id
where(s.dept_id,s.cgpa) in(
    select dept_id,Max(cgpa)
    from students
    group by dept_id
)
order by d.dept_name , s.student_name;
