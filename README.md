# Car Dealership Management System

A simple **Car Dealership Management System** built with **Flask** (Python) and **PostgreSQL**, designed for beginners to learn full-stack development with CRUD operations, search, pagination, and Tailwind CSS styling.

---

## Features

### ✅ Vehicles CRUD
- Add, edit, delete, and list vehicles
- Pagination (6 vehicles per page)
- Search by brand or model
- Styled with Tailwind CSS

### ✅ Salespeople CRUD
- Add, edit, delete, and list salespeople
- Pagination and search
- Styled consistently

### ✅ Customers CRUD
- Add, edit, delete, and list customers
- Pagination and search
- Styled consistently

### ✅ Database
- PostgreSQL used for storing all data
- Tables: `vehicles`, `salespeople`, `customers`, `sales`
- Relationships enforced with foreign keys and `ON DELETE CASCADE`
- Seed data included (10 items per table)

### ✅ UI & Styling
- Responsive design with **Tailwind CSS**
- Custom project colors:  
  - `primary`: #555879  
  - `secondary`: #98A1BC  
  - `accent`: #DED3C4  
  - `background`: #F4EBD3
- Flash messages for feedback

---

## Project Structure

car_dealership/
├── index.py # Main Flask app
├── models/ # Optional Python models
│ └── models.py
├── database/
│ ├── index.py # PostgreSQL connection
│ └── seed/
│ └── seed.sql # Database schema and sample data
├── templates/ # HTML templates
│ ├── base.html
│ ├── index.html
│ ├── create.html
│ ├── edit.html
│ ├── details.html
│ └── stats.html
├── static/
│ └── css/
│ └── style.css # Optional extra CSS
└── requirements.txt # Python dependencies

# Usage

-Navigate to the home page to see the list of vehicles.

-Use Add Vehicle button to create a new vehicle.

-Edit or delete vehicles using the links in the table.

-Use the search box to filter vehicles by brand or model.

-Pagination allows navigating through large lists of vehicles, salespeople, and customers.



# Future Improvements

-Add CRUD for Sales, linking vehicles, customers, and salespeople.

-Implement a Dashboard with statistics and charts.

-Add optional features: images, authentication, ratings, export functionality.