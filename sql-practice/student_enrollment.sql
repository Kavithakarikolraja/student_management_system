/*
• Tables: students(student_id, full_name, city) and enrollments(enrollment_id, student_id, course_name, fee_paid)
• Goal: Find all students from 'Chennai' with more than 1 enrollment, showing student_id, full_name, total_courses, and 
total_fees (using COALESCE for NULL fees), sorted by total_fees descending.
*/

select s.student_id,s.full_name,count(e.course_name) as total_courses,
coalesce(sum(e.fee_paid) ,0) as total_fees
from students s
left join enrollments e
on s.student_id = e.student_id
where s.city = "Chennai"
group by s.student_id,s.full_name
having count(e.enrollment_id) > 1
order by total_fees desc;


/*
• users (user_id, full_name, city)
• orders (order_id, user_id, amount, status) — where status can be 'COMPLETED' or 'CANCELLED'.
Task: Write a single SQL query to find every user's user_id, full_name, and total COMPLETED order amount, including users who 
have zero completed orders (showing 0 instead of NULL). Sort from highest total to lowest.
*/

select u.user_id,u.full_name, 
coalesce(sum(o.amount),0) as total_completed
from users u
left join orders o
on u.user_id = o.user_id
where u.status = "Completed"
group by u.ser_id,u.full_name
order by total_completed desc;
