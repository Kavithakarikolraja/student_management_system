
/*Challenge 1 (LEFT JOIN + COALESCE + ROUND + GROUP BY)

Write a PostgreSQL query to list all departments 
(dept_id, dept_name), total number of students (student_count), 
and average CGPA rounded to 2 decimal places (avg_cgpa, defaulting to 0 if a department has no students), 
ordered by avg_cgpa descending.
*/

select d.dept_id , d.dept_name,count(s.student_id) as student_count,
cast(
    coalesce(avg(s.cgpa),0) as decimal(10,2)
)as avg_cgpa
from departments d 
left join student s
on d.dept_id = s.dept_id
group by d.dept_id,d.dept_name
order by avg_cgpa desc;

/*

Challenge 2 (Many-to-Many Bridge JOIN + GROUP BY + HAVING)

Write a PostgreSQL query to list all skills (skill_id, skill_name) and how many students have 
each skill (student_count), returning only skills with at least 2 students, ordered by student_count descending.

• skills: skill_id, skill_name
• student_skills: student_id, skill_id
*/

select  s.skill_id,s.skill_name,count(st.studdnt_id) as student_count
from skills s
left join student_skills st
on s.skill_id = st.skill_id
group by s.skill_id,s.skill_name
having count(st.student_id) >= 2
order by student_count desc; 

/*
• Tables & Fields:
	• students: student_id, student_name, dept_id, cgpa
	• departments: dept_id, dept_name
	• student_skills: student_id, skill_id
• Prompt: List every student (student_id, student_name), 
their dept_name, and the total number of skills they have (skill_count, showing 0 if they have no skills yet), 
ordered by skill_count descending and student_name ascending.

*/

select s.student_id,s.student_name,d.dept_name,
coalesce(count(sk.skill_id),0)as skill_count
from students s
left join departments d
on s.dept_id = d.dept_id
left join student_skills sk
on s.student_id = sk.student_id
group by s.student_id,s.student_name,d.dept_name
order by skill_count desc,s.student_name