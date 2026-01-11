create database ola_db;
SELECT COUNT(*) FROM rides;
select * from rides;

#1.Retrieve all successful bookings
SELECT * FROM rides 
WHERE Booking_Status = 'Success';

#2.Average ride distance per vehicle type
SELECT Vehicle_Type, avg(Ride_Distance) as avg_ride_distance
FROM rides
GROUP BY Vehicle_Type
ORDER BY avg_ride_distance DESC;

#3.Total rides cancelled by customers
SELECT COUNT(*) AS cancelled_by_customer
FROM rides
WHERE Canceled_Rides_by_Customer != 'Not Cancelled'; #103024

#4.Top 5 customers by number of rides
SELECT Customer_ID, count(Booking_ID) AS Total_rides
FROM rides
GROUP BY Customer_ID
ORDER BY Total_rides DESC LIMIT 5;

#5.Rides cancelled by drivers
SELECT Canceled_Rides_by_Driver, count(*) AS Total
FROM rides
WHERE Canceled_Rides_by_Driver != 'Not Cancelled'
GROUP BY Canceled_Rides_by_Driver;

#6.Max & Min driver ratings for Prime Sedan
SELECT MAX(Driver_Ratings) AS Max_rating,
MIN(Driver_Ratings) AS Min_rating
FROM rides
WHERE Vehicle_Type = 'Prime Sedan'
AND Driver_Ratings != 'Not Rated';

#7.Rides paid using UPI
SELECT *
FROM rides
WHERE Payment_Method = 'UPI';

#8.Average customer rating per vehicle type
SELECT Vehicle_Type, AVG(Customer_Rating) AS ang_customer_rating
FROM rides
WHERE Customer_Rating != 'Not rated'
GROUP BY Vehicle_Type;

#9.Total booking value (successful rides)
SELECT SUM(Booking_Value) AS Total_revenue #35080467
FROM rides
WHERE Booking_Status = 'Success';

#10.Incomplete rides with reason
SELECT Booking_ID, Incomplete_Rides_Reason 
FROM rides
WHERE Booking_Status != 'Success';
