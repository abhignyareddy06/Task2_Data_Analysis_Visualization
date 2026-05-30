-- Top 5 products by sales
SELECT Product_Name, SUM(Sales) AS Total_Sales
FROM dataset
GROUP BY Product_Name
ORDER BY Total_Sales DESC
LIMIT 5;

-- Total sales by category
SELECT Category, SUM(Sales) AS Total_Sales
FROM dataset
GROUP BY Category;

-- Total sales by region
SELECT Region, SUM(Sales) AS Total_Sales
FROM dataset
GROUP BY Region;

-- Average sales by sub-category
SELECT Sub_Category, AVG(Sales) AS Avg_Sales
FROM dataset
GROUP BY Sub_Category;