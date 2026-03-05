Create database sql_exercise;

use sql_exercise;

-- Create Products table
CREATE TABLE Products (
product_id INT PRIMARY KEY,
product_name VARCHAR(100),
 category VARCHAR(50),
unit_price DECIMAL(10, 2)
);

-- Create Sales table
CREATE TABLE Sales (
sale_id INT PRIMARY KEY,
product_id INT,
quantity_sold INT,
sale_date DATE,
total_price DECIMAL(10, 2),
FOREIGN KEY (product_id) REFERENCES Products(product_id)
);

-- Insert sample data into Products table
INSERT INTO Products (product_id, product_name, category, unit_price)
VALUES
(101, 'Laptop', 'Electronics', 500.00),
(102, 'Smartphone', 'Electronics', 300.00),
(103, 'Headphones', 'Electronics', 30.00),
(104, 'Keyboard', 'Electronics', 20.00),
(105, 'Mouse', 'Electronics', 15.00);

-- insert more values
INSERT INTO Products (product_id, product_name, category, unit_price)
VALUES
(106, 'Ear ring', 'Jeweries', 100.00),
(107, 'Chain', 'Jeweries', 150.00),
(108, 'Chain', 'Jeweries', 150.00),
(109, 'Car', 'Vehicle', 1500.00),
(110, 'Truck', 'Vehicle', 2000.00);

-- Insert sample data into Sales table
INSERT INTO Sales (sale_id, product_id, quantity_sold, sale_date,
total_price) VALUES
(1, 101, 5, '2024-01-01', 2500.00),
(2, 102, 3, '2024-01-02', 900.00),
(3, 103, 2, '2024-01-02', 60.00),
(4, 104, 4, '2024-01-03', 80.00),
(5, 105, 6, '2024-01-03', 90.00);

-- insert more values
INSERT INTO  Sales (sale_id, product_id, quantity_sold, sale_date,
total_price) VALUES
(6, 106, 10, '2024-02-03', 1000.00),
(7, 107, 0, '2024-03-03', 0.00),
(8, 108, 1, '2024-02-03', 1500.00),
(9, 109, 3, '2024-04-03', 4500.00),
(10, 110, 0, '2024-03-03', 0.00);

-- Beginner Level
-- 1. Retrieve all columns from the Sales table
SELECT * FROM Sales;

-- 2. Retrieve the product_name and unit_price from the Products table.
select product_name, unit_price from Products;

-- 3. Retrieve the sale_id and sale_date from the Sales table.
select sale_id, sale_date from Sales;

-- 4. Filter the Sales table to show only sales with a total_price greater than $100.
Select * From Sales where total_price > 100;

-- 5. Filter the Products table to show only products in the 'Electronics' category.
Select * from Products where category = 'Electronics';

-- 6. Retrieve the sale_id and total_price from the Sales table for sales made on January 3, 2024.
Select sale_id, total_price from Sales where sale_date = '2024-01-03';

-- 7. Retrieve the product_id and product_name from the Products table for products with a unit_price greater than $100.
Select product_id, product_name from Products where unit_price > 100;

-- 8. Calculate the total revenue generated from all sales in the Sales table.
Select sum(total_price) from Sales;

-- 9. Calculate the average unit_price of products in the Products table.
Select avg(unit_price) from Products;

-- 10. Calculate the total quantity_sold from the Sales table.
Select sum(quantity_sold) from Sales;

-- 11. Count Sales Per Day from the Sales table
Select sale_date, sum(total_price) from Sales group by sale_date;

-- 12. Retrieve product_name and unit_price from the Products table with the Highest Unit Price.
Select product_name, unit_price from Products order by unit_price desc limit 1;

-- 13. Retrieve the sale_id, product_id, and total_price from the Sales table for sales with a
-- quantity_sold greater than 4.
Select sale_id, product_id, total_price from Sales where quantity_sold > 4;

-- 14. Retrieve the product_name and unit_price from the Products table, ordering the results 
-- by unit_price in descending order.
Select product_name, unit_price from Products order by unit_price desc;

-- 15. Retrieve the total_price of all sales, rounding the values to two decimal places.
Select round(sum(total_price), 2) from Sales;

-- 16. Calculate the average total_price of sales in the Sales table.
Select avg(total_price) from Sales;

-- 17. Retrieve the sale_id and sale_date from the Sales table, formatting the sale_date as 'YYYY-MMDD'.
Select sale_id, DATE_FORMAT(sale_date, '%Y-%m%d') AS formatted_sale_date  from Sales;

-- 18. Calculate the total revenue generated from sales of products in the 'Electronics' category.
Select sum(unit_price) from Products where category = 'Electronics';

-- 19. Retrieve the product_name and unit_price from the Products table, filtering the unit_price
-- to show only values between $20 and $600.
Select product_name, unit_price from Products where unit_price between 20 and 600;

-- 20. Retrieve the product_name and category from the Products table, ordering the results by 
-- category in ascending order.
Select product_name, category from Products order by category Asc;

-- Intermediate Level
-- 1. Calculate the total quantity_sold of products in the 'Electronics' category.
Select sum(s.quantity_sold) as total_quantity_sold
From Sales as s
Join Products as p on s.product_id = p.product_id
Where p.category = 'Electronics';

-- 2. Retrieve the product_name and total_price from the Sales table, calculating the total_price as 
-- quantity_sold multiplied by unit_price.
Select p.product_name, (s.quantity_sold * p.unit_price) As total_price
From Sales As s
Join Products As p on s.product_id = p.product_id;

-- 3. Identify the Most Frequently Sold Product from Sales table.
Select p.product_name, sum(s.quantity_sold) As total_sold
From Sales As s
Join Products As p on s.product_id = p.product_id
Group by p.product_name
order by total_sold  Desc Limit 1;

-- 4. Find the Products Not Sold from Products table.
Select p.product_name, s.quantity_sold
From Sales As s
Join Products As p on s.product_id = p.product_id
Where s.quantity_sold = 0;

-- 5. Calculate the total revenue generated from sales for each product category.
Select p.category, sum(s.total_price) As total_revenue
From Sales As s
Join Products As p on s.product_id = p.product_id
Group by p.category;

-- 6. Find the product category with the highest average unit price.
Select p.category, avg(p.unit_price) as avg_unit_price
From Sales As s
Join Products As p on s.product_id = p.product_id
Group by p.category
Order by avg_unit_price desc limit 1;

-- 7. Identify products with total sales exceeding 30.
Select p.product_name, s.quantity_sold
From Sales As s
Join Products As p on s.product_id = p.product_id
Where s.quantity_sold > 3;

-- 8. Count the number of sales made in each month.
Select sum(quantity_sold) As sale_per_month, sale_date
From Sales 
Group by sale_date
Order by sale_per_month;

-- 9. Retrieve Sales Details for Products with 'Smart' in Their Name.
Select * From Sales As s
Join Products As p on p.product_id = s.product_id
Where p.product_name Like 'Smart';

-- 10. Determine the average quantity sold for products with a unit price greater than $100.
Select avg(s.quantity_sold) As avg_quantity
From Sales As s
Join Products As p on p.product_id = s.product_id
where p.unit_price > 100;

-- 11. Retrieve the product name and total sales revenue for each product.
Select p.product_name, sum(s.total_price) As total_sale
From Sales As s
Join Products As p on p.product_id = s.product_id
group by p.product_name;

-- 12. List all sales along with the corresponding product names
Select p.product_name, s.*
From Sales As s
Join Products As p on p.product_id = s.product_id;

-- 13. Retrieve the product name and total sales revenue for each product.
Select p.product_name, sum(s.total_price) As total_sale
From Sales As s
Join Products As p on p.product_id = s.product_id
group by p.product_name;

-- 14. Rank products based on total sales revenue.
Select p.product_name, 
sum(s.total_price) As total_sale,
Rank() over (order by sum(s.total_price) Desc) As total_rank
From Sales As s
Join Products As p on p.product_id = s.product_id
group by p.product_name
order by total_sale desc;

-- 15. Calculate the running total revenue for each product category.
Select p.category, sum(s.total_price) As total_revenue
From Sales As s
Join Products As p on s.product_id = p.product_id
Group by p.category;

-- 16. Categorize sales as "High", "Medium", or "Low" based on total price.
Select p.product_name, s.*,
Case 
When s.total_price >= 2000 then 'High'
When s.total_price >= 500 then 'Medium'
Else 'Low' End
As categorized_price
From Sales As s
Join Products As p on p.product_id = s.product_id;

-- 17. Identify sales where the quantity sold is greater than the average quantity sold.
Select p.product_name, s.*,
(Case 
When s.quantity_sold > (select avg(quantity_sold) from Sales) then 'Above average'
Else 'Below average' End) As quanity_category
From Sales As s
Join Products As p on p.product_id = s.product_id;

-- 18. Extract the month and year from the sale date and count the number of sales for each month.
Select year(sale_date) As sale_year, month(sale_date) As sale_month, count(*) As total_year
From Sales
Group by year(sale_date) , month(sale_date)
Order by year(sale_date) , month(sale_date);

-- 19. Calculate the number of days between the current date and the sale date for each sale.
Select *, datediff(curdate() , date(sale_date))  As period
From Sales
order by sale_date;

-- 20. Identify sales made during weekdays versus weekends.
Select *,
Case
When day(sale_date)  in (2, 6) then 'Weekday'
Else 'Weekend' End As sale_day
From Sales;


-- Advanced Level
-- 1. List the Top 3 Products by Revenue Contribution Percentage.
With product_totals As 
(
Select p.product_name, sum(s.total_price) As product_revenue
From Sales As s
Join Products As p on p.product_id = s.product_id
group by p.product_name
), 
total_revenue As (Select sum(product_revenue) As revenue from product_totals)

Select pt.product_name, pt.product_revenue, 
Round(100 * pt.product_revenue / tr.revenue ,2) As percent
From product_totals pt
Cross Join total_revenue tr
Order by percent desc limit 3
;

Select product_name, unit_price from Products order by unit_price desc limit 1;

-- 2. Write a query to create a view named Total_Sales that displays the total sales amount for each
-- product along with their names and categories.

-- 3. Retrieve the product details (name, category, unit price) for products that have a quantity sold
-- greater than the average quantity sold across all products.

-- 4. Explain the significance of indexing in SQL databases and provide an example scenario where
-- indexing could significantly improve query performance in the given schema.

-- 5. Add a foreign key constraint to the Sales table that references the product_id column in the
-- Products table.

-- 6. Create a view named Top_Products that lists the top 3 products based on the total quantity sold.

-- 7. Implement a transaction that deducts the quantity sold from the Products table when a sale is
-- made in the Sales table, ensuring that both operations are either committed or rolled back
-- together.

-- 8. Create a query that lists the product names along with their corresponding sales count.

-- 9. Write a query to find all sales where the total price is greater than the average total price of all
-- sales.

-- 10. Analyze the performance implications of indexing the sale_date column in the Sales table,
-- considering the types of queries commonly executed against this column.

-- 11. Add a check constraint to the quantity_sold column in the Sales table to ensure that the quantity
-- sold is always greater than zero.

-- 12. Create a view named Product_Sales_Info that displays product details along with the total number
-- of sales made for each product.

-- 13. Develop a stored procedure named Update_Unit_Price that updates the unit price of a product in
-- the Products table based on the provided product_id.

-- 14. Implement a transaction that inserts a new product into the Products table and then adds a
-- corresponding sale record into the Sales table, ensuring that both operations are either fully
-- completed or fully rolled back.

-- 15. Write a query that calculates the total revenue generated from each category of products for the
-- year 2024.
