# Ola-Ride-Insights
using MySQL, Python, Excel, Streamlit, PowerBI
# 🚖 Ola Ride Insights – End-to-End Data Analytics Project

## 📌 Project Overview

The **Ola Ride Insights** project is an end-to-end data analytics solution built to analyze ride-sharing data and extract actionable business insights. The project follows an industry-standard analytics workflow, starting from raw data cleaning to interactive dashboards and a web application.

The goal of this project is to support **data-driven decision-making** by understanding ride demand patterns, cancellations, revenue trends, and customer/driver ratings.

---

## 🎯 Business Objectives

* Identify peak demand hours to optimize driver allocation
* Analyze ride cancellations and their root causes
* Understand revenue distribution across payment methods
* Evaluate customer and driver satisfaction using ratings
* Present insights through dashboards and an interactive web app

---

## 🧩 Project Architecture

```
Excel → Python (Jupyter) → SQL → Power BI → Streamlit
```

Each tool is used for a specific purpose, ensuring clarity, scalability, and professional best practices.

---

## 📂 Dataset

* **Source:** Ola ride booking dataset
* **File Used:** `OLA_Final_Clean.csv`
* **Domain:** Ride-Sharing & Mobility Analytics

The dataset contains booking details, ride status, vehicle type, ratings, payment methods, distance, and revenue information.

---

## 🛠️ Tools & Technologies

| Tool                               | Purpose                               |
| ---------------------------------- | ------------------------------------- |
| Excel                              | Basic data formatting & validation    |
| Python (Pandas, NumPy, Matplotlib) | Data cleaning, preprocessing & EDA    |
| SQL                                | Business queries & insight validation |
| Power BI                           | Interactive dashboards & KPIs         |
| Streamlit                          | Web-based analytics application       |

---

## 🔍 Data Cleaning & Preprocessing

* Handled missing values based on business logic (e.g., cancellations, ratings)
* Standardized date, time, and numeric formats
* Created derived features such as:

  * Ride hour
  * Ride completion flag
* Ensured dataset readiness for SQL, BI, and deployment

---

## 📊 Exploratory Data Analysis (EDA)

EDA was performed in **Jupyter Notebook** to understand:

* Booking status distribution
* Ride demand by hour and day
* Vehicle type usage
* Cancellation reasons
* Revenue and payment trends
* Customer vs driver ratings

Key insights from EDA were later validated using SQL queries.

---

## 🗄️ SQL Analysis

SQL was used to answer structured business questions, including:

* Successful vs cancelled bookings
* Average ride distance per vehicle type
* Total booking value for completed rides
* Top customers by ride count and revenue
* Cancellation reasons by customers and drivers

These queries ensured analytical accuracy and supported dashboard creation.

---

## 📈 Power BI Dashboard

The Power BI dashboard includes the following views:

### 1. Overall View

* Ride volume over time
* Booking status breakdown

### 2. Vehicle Type View

* Top vehicle types by ride distance

### 3. Revenue View

* Revenue by payment method
* Top customers by booking value

### 4. Cancellation View

* Customer cancellation reasons
* Driver cancellation reasons

### 5. Ratings View

* Customer ratings distribution
* Driver ratings distribution
* Customer vs driver ratings comparison

The dashboard is fully interactive with slicers and KPIs.

---

## 🌐 Streamlit Application

A Streamlit web application was built to:

* Display key KPIs (total rides, revenue, cancellation rate)
* Provide interactive filters (vehicle type)
* Visualize trends using charts
* Show sample ride records
* Optionally embed the Power BI dashboard

### Run the Streamlit App Locally

```bash
pip install streamlit
streamlit run app.py
```

---

## 📁 Project Structure

```
OLA_RIDE_PROJECT/
│
├── OLA_Final_Clean.csv
├── app.py
├── README.md
```

---

## 📌 Key Insights Summary

* Majority of rides are successfully completed, indicating stable operations
* Ride demand peaks during office commute and evening hours
* Economy vehicles drive volume, while premium vehicles show higher ratings
* Digital payment methods contribute the majority of revenue
* Addressing common cancellation reasons can significantly improve efficiency

---

## 🚀 Conclusion

This project demonstrates a complete data analytics lifecycle — from raw data to actionable insights and deployment. By combining Python, SQL, Power BI, and Streamlit, the project showcases both **technical depth** and **business understanding**, making it suitable for real-world analytics roles.

---

## 📬 Contact

**Author:** Aditya

Feel free to explore the repository and reach out for collaboration or feedback.
