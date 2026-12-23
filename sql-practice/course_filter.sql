/*
• Tables:
	• courses (course_id INT, title VARCHAR, category VARCHAR)
	• enrollments (enroll_id INT, course_id INT, fee_paid DECIMAL, payment_status VARCHAR)
• Requirements:
	1. Show every course's course_id, title, paid_students count, and total_revenue (formatted to 2 decimal places, displaying 0.00 instead of NULL when a course has 0 paid enrollments).
	2. Filter to include only courses in the 'Backend' category (WHERE c.category = 'Backend').
	3. Only count enrollments where payment_status = 'paid'—without accidentally hiding 'Backend' courses that have 0 paid enrollments! (Hint: Put AND e.payment_status = 'paid' inside the LEFT JOIN ... ON condition, not in WHERE!)
	4. Keep only courses with total_revenue >= 5000 (using HAVING), ordered by total_revenue descending.

*/



select c.course_id,c.title,count(e.payment_status) as paid_students_count,
cast(coalesce(sum(e.fee_paid),0) as decimal(10,2))as total_revenue
from courses c
left join enrollments e
on c.course_id = e.course_id and e.payment_status = 'paid'
where c.category = 'Backend'
group by c.course_id ,c.title
having coalesce(sum(e.fee_paid),0) >= 5000
order by total_revenue desc;