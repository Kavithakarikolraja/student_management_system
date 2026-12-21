/*Write the SQL query for orders (order_id, customer_id, amount, status):
• Filter for status = 'completed'
• Group by customer_id
• Keep only customers with at least 3 orders and SUM(amount) > 5000
• Order by total_spent descending*/

select customer_id, sum(amount) as total_spent
from orders
where status = 'completed'
group by customer_id 
having count(order_id) >= 3 and sum(amount) > 5000
order by total_spent desc;