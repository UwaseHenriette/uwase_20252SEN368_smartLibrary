# Smart Library Live Innovation Dashboard

## 1. Overview

The Smart Library Live Innovation Dashboard is a web-based analytics application developed using Python and Streamlit. It connects to Oracle Database 21c to display live library lending data.

## 2. Technologies Used

- Python
- Streamlit
- Oracle Database 21c
- python-oracledb
- Pandas

## 3. Main Features

- Displays the total number of borrower institutions.
- Displays the total number of interlibrary loan transactions.
- Displays the total number of publications.
- Allows users to search borrower institutions.
- Filters borrower records by country.
- Displays transactions by year.
- Shows circulation statistics by country.
- Displays the top 10 countries by circulation.

## 4. Database Connection

The application connects to the "ORCLPDB" Oracle service using the "SMART_LIBRARY" database account. The database password is entered through the application's password field and is not stored in the source code.

## 5. Security Considerations

- Database credentials are entered at runtime.
- Search filters use bind variables to avoid SQL injection.
- The dashboard currently provides read-only analytics.
- Database business rules and security controls remain implemented in Oracle PL/SQL.

## 6. How to Run the Application

### 1. Install Python.

### 2. Install the required packages using:
   
   "pip install -r requirements.txt"

### 3. Start the application using:
   
   "python -m streamlit run app.py"

### 4. Enter the database password in the sidebar.

### 5. View the live dashboard.

### 7. Expected Result

The dashboard provides interactive visual reports based on records stored in Oracle Database 21c.

### 8. Future Improvements

- Add more advanced analytics.
- Improve user access management.
- Expand reporting features.
- Introduce additional library management functions.
