# Bike Showroom Sales & Marketing Analysis Application

A comprehensive Flask-based web application for managing bike showroom sales, customer relationships, marketing campaigns, and analytics. This project is designed for Malpani Bajaj showroom as an On-Job Training (OJT) college project.

## 🎯 Features

### 1. Dashboard
- Total monthly sales counter
- Revenue summary
- Sales growth percentage
- Best-selling model indicator
- Seasonal sales graph
- Recent sales table

### 2. Sales Entry
- Add new sales with date, model, and price
- Payment type selection (Cash/Finance)
- Customer details capture
- View recent sales list

### 3. Customer Management
- Customer database with contact information
- Village/town tracking
- Follow-up status management
- Service reminder dates
- Add/Edit customer functionality

### 4. Marketing Campaign Tracker
- Campaign creation with name and duration
- Lead tracking
- Conversion rate calculation
- Campaign status (Active/Upcoming/Ended)

### 5. Analytics Page
- Model-wise sales pie chart
- Model-wise revenue bar chart
- Monthly sales trend line graph
- Seasonal comparison chart
- Key insights (Best model, Peak season, Low season)
- Detailed statistics table

## 🛠️ Technology Stack

- **Frontend**: HTML, CSS, JavaScript
- **Backend**: Python Flask
- **Charts**: Chart.js
- **UI Framework**: Bootstrap 5

## 📁 Project Structure

```
Bike Showroom Sales & Marketing Analysis Application/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── templates/            # HTML templates
│   ├── index.html       # Dashboard
│   ├── sales.html       # Sales Entry
│   ├── customers.html   # Customer Management
│   ├── marketing.html   # Marketing Campaigns
│   ├── analytics.html   # Analytics & Reports
│   └── login.html       # Login Page
├── static/
│   ├── css/            # Stylesheets
│   └── js/             # JavaScript files
└── README.md            # This file
```

## 🚀 Installation & Setup

1. **Install Python** (if not already installed)
   - Download from https://www.python.org/downloads/

2. **Install Dependencies**
   
```
bash
   pip install -r requirements.txt
   
```

3. **Run the Application**
   
```
bash
   python app.py
   
```

4. **Access the Application**
   - Open browser: http://127.0.0.1:5000

## 🔐 Login Credentials

- **Username**: `aditi123`
- **Password**: `admin123`

## 📊 Sample Data

The application comes with pre-loaded sample data:
- **100 Sales** across all months of 2024
- **10 Customers** from local villages
- **5 Marketing Campaigns** throughout the year
- Various bike models (Pulsar, Avenger, NS, Dominar, Platina, Discover, CT)

## 📈 Dashboard Highlights

### Current Month (December 2024)
- **Sales**: 14 bikes
- **Revenue**: ₹17,85,000
- **Growth**: +14.42% vs previous month
- **Best Model**: Avenger 220

### Seasonal Analysis
- **Winter** (Dec-Feb): ₹41,60,000 - Peak Season
- **Festive** (Oct-Nov): ₹28,35,000
- **Monsoon** (Jun-Sep): ₹24,50,000
- **Summer** (Mar-May): ₹18,20,000

### Marketing Campaigns
- **Diwali Dhamaka**: 300 leads, 25% conversion
- **Year End Sale**: 250 leads, 24% conversion

## 🎓 For College Presentation

This application demonstrates:
1. CRUD operations (Create, Read, Update, Delete)
2. Data visualization with charts
3. API development with Flask
4. Database concepts
5. Responsive web design
6. Business intelligence basics

## 📝 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/dashboard` | GET | Dashboard data |
| `/api/sales` | GET | All sales |
| `/api/add-sale` | POST | Add new sale |
| `/api/customers` | GET | All customers |
| `/api/add-customer` | POST | Add customer |
| `/api/campaigns` | GET | All campaigns |
| `/api/add-campaign` | POST | Add campaign |
| `/api/analytics` | GET | Analytics data |
| `/api/login` | POST | User login |

## 🎨 Color Scheme

- **Primary**: #e60000 (Bajaj Red)
- **Secondary**: #1a1a1a (Dark Gray)
- **Background**: #f8f9fa (Light Gray)

## 👨‍💻 Developer Notes

- The application uses in-memory data storage for simplicity
- Data resets when the server restarts
- For production, integrate with MySQL/SQLite database
- Add password hashing for secure authentication

---

**Project for OJT - Malpani Bajaj Showroom**
