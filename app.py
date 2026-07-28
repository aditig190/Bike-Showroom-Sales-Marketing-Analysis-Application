from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from datetime import datetime, timedelta
import random

app = Flask(__name__)
app.secret_key = 'bajaj_showroom_secret_key_2024'

# ==================== DUMMY DATA ====================

# Dummy customers
customers = [
    {'id': 1, 'name': 'Rajesh Kumar', 'phone': '9876543210', 'village': 'Sangamner', 'followup_status': 'Completed', 'service_reminder': '2024-12-15', 'created_at': '2024-01-15'},
    {'id': 2, 'name': 'Suresh Patil', 'phone': '9876543211', 'village': 'Rahata', 'followup_status': 'Pending', 'service_reminder': '2024-12-20', 'created_at': '2024-02-10'},
    {'id': 3, 'name': 'Ajit Singh', 'phone': '9876543212', 'village': 'Shrirampur', 'followup_status': 'Follow-up Required', 'service_reminder': '2024-12-18', 'created_at': '2024-03-05'},
    {'id': 4, 'name': 'Vikram Joshi', 'phone': '9876543213', 'village': 'Sangamner', 'followup_status': 'Completed', 'service_reminder': '2025-01-10', 'created_at': '2024-04-20'},
    {'id': 5, 'name': 'Pravin More', 'phone': '9876543214', 'village': 'Rahata', 'followup_status': 'Pending', 'service_reminder': '2025-01-15', 'created_at': '2024-05-12'},
    {'id': 6, 'name': 'Dinesh Kharde', 'phone': '9876543215', 'village': 'Shrirampur', 'followup_status': 'Completed', 'service_reminder': '2025-02-01', 'created_at': '2024-06-08'},
    {'id': 7, 'name': 'Santosh Mane', 'phone': '9876543216', 'village': 'Sangamner', 'followup_status': 'Follow-up Required', 'service_reminder': None, 'created_at': '2024-07-22'},
    {'id': 8, 'name': 'Nitin Wagh', 'phone': '9876543217', 'village': 'Rahata', 'followup_status': 'Completed', 'service_reminder': '2025-02-10', 'created_at': '2024-08-14'},
    {'id': 9, 'name': 'Amol Deshmukh', 'phone': '9876543218', 'village': 'Sangamner', 'followup_status': 'Pending', 'service_reminder': '2025-03-01', 'created_at': '2024-09-05'},
    {'id': 10, 'name': 'Rahul Shinde', 'phone': '9876543219', 'village': 'Shrirampur', 'followup_status': 'Completed', 'service_reminder': None, 'created_at': '2024-10-18'}
]

# Dummy sales with proper distribution across months
sales = [
    {'id': 1, 'date': '2024-01-05', 'model': 'Pulsar 150', 'price': 95000, 'payment_type': 'Cash', 'customer_name': 'Rajesh Kumar', 'customer_id': 1},
    {'id': 2, 'date': '2024-01-08', 'model': 'Avenger 220', 'price': 150000, 'payment_type': 'Finance', 'customer_name': 'Suresh Patil', 'customer_id': 2},
    {'id': 3, 'date': '2024-01-12', 'model': 'Platina 125', 'price': 65000, 'payment_type': 'Cash', 'customer_name': 'Ajit Singh', 'customer_id': 3},
    {'id': 4, 'date': '2024-01-15', 'model': 'NS 200', 'price': 145000, 'payment_type': 'Finance', 'customer_name': 'Vikram Joshi', 'customer_id': 4},
    {'id': 5, 'date': '2024-01-18', 'model': 'Pulsar 200', 'price': 125000, 'payment_type': 'Cash', 'customer_name': 'Pravin More', 'customer_id': 5},
    {'id': 6, 'date': '2024-01-20', 'model': 'Discover 125', 'price': 85000, 'payment_type': 'Finance', 'customer_name': 'Dinesh Kharde', 'customer_id': 6},
    {'id': 7, 'date': '2024-01-22', 'model': 'Dominar 400', 'price': 220000, 'payment_type': 'Finance', 'customer_name': 'Santosh Mane', 'customer_id': 7},
    {'id': 8, 'date': '2024-01-25', 'model': 'Pulsar 125', 'price': 95000, 'payment_type': 'Cash', 'customer_name': 'Nitin Wagh', 'customer_id': 8},
    {'id': 9, 'date': '2024-01-27', 'model': 'Avenger 160', 'price': 120000, 'payment_type': 'Finance', 'customer_name': 'Amol Deshmukh', 'customer_id': 9},
    {'id': 10, 'date': '2024-01-28', 'model': 'CT 100', 'price': 45000, 'payment_type': 'Cash', 'customer_name': 'Rahul Shinde', 'customer_id': 10},
    {'id': 11, 'date': '2024-01-29', 'model': 'Platina 100', 'price': 55000, 'payment_type': 'Cash', 'customer_name': 'Rajesh Kumar', 'customer_id': 1},
    {'id': 12, 'date': '2024-01-30', 'model': 'NS 160', 'price': 145000, 'payment_type': 'Finance', 'customer_name': 'Suresh Patil', 'customer_id': 2},
    {'id': 13, 'date': '2024-02-03', 'model': 'Pulsar 150', 'price': 95000, 'payment_type': 'Cash', 'customer_name': 'Ajit Singh', 'customer_id': 3},
    {'id': 14, 'date': '2024-02-07', 'model': 'Discover 150', 'price': 85000, 'payment_type': 'Finance', 'customer_name': 'Vikram Joshi', 'customer_id': 4},
    {'id': 15, 'date': '2024-02-10', 'model': 'Avenger 220', 'price': 150000, 'payment_type': 'Finance', 'customer_name': 'Pravin More', 'customer_id': 5},
    {'id': 16, 'date': '2024-02-14', 'model': 'Platina 125', 'price': 65000, 'payment_type': 'Cash', 'customer_name': 'Dinesh Kharde', 'customer_id': 6},
    {'id': 17, 'date': '2024-02-18', 'model': 'NS 200', 'price': 145000, 'payment_type': 'Finance', 'customer_name': 'Santosh Mane', 'customer_id': 7},
    {'id': 18, 'date': '2024-02-21', 'model': 'Pulsar 180', 'price': 125000, 'payment_type': 'Cash', 'customer_name': 'Nitin Wagh', 'customer_id': 8},
    {'id': 19, 'date': '2024-02-24', 'model': 'Dominar 250', 'price': 180000, 'payment_type': 'Finance', 'customer_name': 'Amol Deshmukh', 'customer_id': 9},
    {'id': 20, 'date': '2024-02-26', 'model': 'CT 100', 'price': 45000, 'payment_type': 'Cash', 'customer_name': 'Rahul Shinde', 'customer_id': 10},
    {'id': 21, 'date': '2024-02-28', 'model': 'Platina 100', 'price': 55000, 'payment_type': 'Cash', 'customer_name': 'Rajesh Kumar', 'customer_id': 1},
    {'id': 22, 'date': '2024-02-29', 'model': 'Discover 125', 'price': 85000, 'payment_type': 'Finance', 'customer_name': 'Suresh Patil', 'customer_id': 2},
    {'id': 23, 'date': '2024-03-02', 'model': 'Pulsar 150', 'price': 95000, 'payment_type': 'Cash', 'customer_name': 'Ajit Singh', 'customer_id': 3},
    {'id': 24, 'date': '2024-03-08', 'model': 'Avenger 160', 'price': 120000, 'payment_type': 'Finance', 'customer_name': 'Vikram Joshi', 'customer_id': 4},
    {'id': 25, 'date': '2024-03-12', 'model': 'NS 160', 'price': 145000, 'payment_type': 'Finance', 'customer_name': 'Pravin More', 'customer_id': 5},
    {'id': 26, 'date': '2024-03-18', 'model': 'Platina 125', 'price': 65000, 'payment_type': 'Cash', 'customer_name': 'Dinesh Kharde', 'customer_id': 6},
    {'id': 27, 'date': '2024-03-22', 'model': 'Pulsar 200', 'price': 125000, 'payment_type': 'Cash', 'customer_name': 'Santosh Mane', 'customer_id': 7},
    {'id': 28, 'date': '2024-03-25', 'model': 'Discover 125', 'price': 85000, 'payment_type': 'Finance', 'customer_name': 'Nitin Wagh', 'customer_id': 8},
    {'id': 29, 'date': '2024-03-28', 'model': 'CT 100', 'price': 45000, 'payment_type': 'Cash', 'customer_name': 'Amol Deshmukh', 'customer_id': 9},
    {'id': 30, 'date': '2024-03-30', 'model': 'Platina 100', 'price': 55000, 'payment_type': 'Cash', 'customer_name': 'Rahul Shinde', 'customer_id': 10},
    {'id': 31, 'date': '2024-04-05', 'model': 'Pulsar 125', 'price': 95000, 'payment_type': 'Cash', 'customer_name': 'Rajesh Kumar', 'customer_id': 1},
    {'id': 32, 'date': '2024-04-10', 'model': 'Avenger 160', 'price': 120000, 'payment_type': 'Finance', 'customer_name': 'Suresh Patil', 'customer_id': 2},
    {'id': 33, 'date': '2024-04-15', 'model': 'NS 160', 'price': 145000, 'payment_type': 'Finance', 'customer_name': 'Ajit Singh', 'customer_id': 3},
    {'id': 34, 'date': '2024-04-20', 'model': 'Platina 100', 'price': 55000, 'payment_type': 'Cash', 'customer_name': 'Vikram Joshi', 'customer_id': 4},
    {'id': 35, 'date': '2024-04-25', 'model': 'Discover 125', 'price': 85000, 'payment_type': 'Finance', 'customer_name': 'Pravin More', 'customer_id': 5},
    {'id': 36, 'date': '2024-04-28', 'model': 'CT 100', 'price': 45000, 'payment_type': 'Cash', 'customer_name': 'Dinesh Kharde', 'customer_id': 6},
    {'id': 37, 'date': '2024-05-04', 'model': 'Pulsar 150', 'price': 95000, 'payment_type': 'Cash', 'customer_name': 'Santosh Mane', 'customer_id': 7},
    {'id': 38, 'date': '2024-05-10', 'model': 'Avenger 220', 'price': 150000, 'payment_type': 'Finance', 'customer_name': 'Nitin Wagh', 'customer_id': 8},
    {'id': 39, 'date': '2024-05-18', 'model': 'NS 200', 'price': 145000, 'payment_type': 'Finance', 'customer_name': 'Amol Deshmukh', 'customer_id': 9},
    {'id': 40, 'date': '2024-05-22', 'model': 'Platina 125', 'price': 65000, 'payment_type': 'Cash', 'customer_name': 'Rahul Shinde', 'customer_id': 10},
    {'id': 41, 'date': '2024-05-28', 'model': 'Discover 150', 'price': 85000, 'payment_type': 'Finance', 'customer_name': 'Rajesh Kumar', 'customer_id': 1},
    {'id': 42, 'date': '2024-06-05', 'model': 'Pulsar 200', 'price': 125000, 'payment_type': 'Cash', 'customer_name': 'Suresh Patil', 'customer_id': 2},
    {'id': 43, 'date': '2024-06-12', 'model': 'Avenger 160', 'price': 120000, 'payment_type': 'Finance', 'customer_name': 'Ajit Singh', 'customer_id': 3},
    {'id': 44, 'date': '2024-06-20', 'model': 'NS 160', 'price': 145000, 'payment_type': 'Finance', 'customer_name': 'Vikram Joshi', 'customer_id': 4},
    {'id': 45, 'date': '2024-06-28', 'model': 'Platina 100', 'price': 55000, 'payment_type': 'Cash', 'customer_name': 'Pravin More', 'customer_id': 5},
    {'id': 46, 'date': '2024-07-05', 'model': 'Pulsar 150', 'price': 95000, 'payment_type': 'Cash', 'customer_name': 'Dinesh Kharde', 'customer_id': 6},
    {'id': 47, 'date': '2024-07-12', 'model': 'Discover 125', 'price': 85000, 'payment_type': 'Finance', 'customer_name': 'Santosh Mane', 'customer_id': 7},
    {'id': 48, 'date': '2024-07-18', 'model': 'CT 100', 'price': 45000, 'payment_type': 'Cash', 'customer_name': 'Nitin Wagh', 'customer_id': 8},
    {'id': 49, 'date': '2024-07-25', 'model': 'Avenger 160', 'price': 120000, 'payment_type': 'Finance', 'customer_name': 'Amol Deshmukh', 'customer_id': 9},
    {'id': 50, 'date': '2024-07-30', 'model': 'NS 160', 'price': 145000, 'payment_type': 'Finance', 'customer_name': 'Rahul Shinde', 'customer_id': 10},
    {'id': 51, 'date': '2024-08-04', 'model': 'Pulsar 180', 'price': 125000, 'payment_type': 'Cash', 'customer_name': 'Rajesh Kumar', 'customer_id': 1},
    {'id': 52, 'date': '2024-08-10', 'model': 'Platina 125', 'price': 65000, 'payment_type': 'Cash', 'customer_name': 'Suresh Patil', 'customer_id': 2},
    {'id': 53, 'date': '2024-08-15', 'model': 'Dominar 250', 'price': 180000, 'payment_type': 'Finance', 'customer_name': 'Ajit Singh', 'customer_id': 3},
    {'id': 54, 'date': '2024-08-20', 'model': 'Discover 150', 'price': 85000, 'payment_type': 'Finance', 'customer_name': 'Vikram Joshi', 'customer_id': 4},
    {'id': 55, 'date': '2024-08-25', 'model': 'Pulsar 125', 'price': 95000, 'payment_type': 'Cash', 'customer_name': 'Pravin More', 'customer_id': 5},
    {'id': 56, 'date': '2024-08-29', 'model': 'Avenger 220', 'price': 150000, 'payment_type': 'Finance', 'customer_name': 'Dinesh Kharde', 'customer_id': 6},
    {'id': 57, 'date': '2024-09-03', 'model': 'NS 200', 'price': 145000, 'payment_type': 'Finance', 'customer_name': 'Santosh Mane', 'customer_id': 7},
    {'id': 58, 'date': '2024-09-08', 'model': 'Pulsar 150', 'price': 95000, 'payment_type': 'Cash', 'customer_name': 'Nitin Wagh', 'customer_id': 8},
    {'id': 59, 'date': '2024-09-12', 'model': 'Platina 100', 'price': 55000, 'payment_type': 'Cash', 'customer_name': 'Amol Deshmukh', 'customer_id': 9},
    {'id': 60, 'date': '2024-09-16', 'model': 'Discover 125', 'price': 85000, 'payment_type': 'Finance', 'customer_name': 'Rahul Shinde', 'customer_id': 10},
    {'id': 61, 'date': '2024-09-20', 'model': 'Avenger 160', 'price': 120000, 'payment_type': 'Finance', 'customer_name': 'Rajesh Kumar', 'customer_id': 1},
    {'id': 62, 'date': '2024-09-24', 'model': 'CT 100', 'price': 45000, 'payment_type': 'Cash', 'customer_name': 'Suresh Patil', 'customer_id': 2},
    {'id': 63, 'date': '2024-09-27', 'model': 'Pulsar 200', 'price': 125000, 'payment_type': 'Cash', 'customer_name': 'Ajit Singh', 'customer_id': 3},
    {'id': 64, 'date': '2024-09-29', 'model': 'NS 160', 'price': 145000, 'payment_type': 'Finance', 'customer_name': 'Vikram Joshi', 'customer_id': 4},
    {'id': 65, 'date': '2024-10-03', 'model': 'Pulsar 150', 'price': 95000, 'payment_type': 'Cash', 'customer_name': 'Pravin More', 'customer_id': 5},
    {'id': 66, 'date': '2024-10-06', 'model': 'Avenger 220', 'price': 150000, 'payment_type': 'Finance', 'customer_name': 'Dinesh Kharde', 'customer_id': 6},
    {'id': 67, 'date': '2024-10-10', 'model': 'Dominar 400', 'price': 220000, 'payment_type': 'Finance', 'customer_name': 'Santosh Mane', 'customer_id': 7},
    {'id': 68, 'date': '2024-10-14', 'model': 'NS 200', 'price': 145000, 'payment_type': 'Finance', 'customer_name': 'Nitin Wagh', 'customer_id': 8},
    {'id': 69, 'date': '2024-10-18', 'model': 'Discover 150', 'price': 85000, 'payment_type': 'Cash', 'customer_name': 'Amol Deshmukh', 'customer_id': 9},
    {'id': 70, 'date': '2024-10-22', 'model': 'Pulsar 200', 'price': 125000, 'payment_type': 'Cash', 'customer_name': 'Rahul Shinde', 'customer_id': 10},
    {'id': 71, 'date': '2024-10-25', 'model': 'Platina 125', 'price': 65000, 'payment_type': 'Cash', 'customer_name': 'Rajesh Kumar', 'customer_id': 1},
    {'id': 72, 'date': '2024-10-27', 'model': 'Avenger 160', 'price': 120000, 'payment_type': 'Finance', 'customer_name': 'Suresh Patil', 'customer_id': 2},
    {'id': 73, 'date': '2024-10-29', 'model': 'NS 160', 'price': 145000, 'payment_type': 'Finance', 'customer_name': 'Ajit Singh', 'customer_id': 3},
    {'id': 74, 'date': '2024-10-31', 'model': 'Pulsar 180', 'price': 125000, 'payment_type': 'Cash', 'customer_name': 'Vikram Joshi', 'customer_id': 4},
    {'id': 75, 'date': '2024-11-02', 'model': 'Pulsar 150', 'price': 95000, 'payment_type': 'Cash', 'customer_name': 'Pravin More', 'customer_id': 5},
    {'id': 76, 'date': '2024-11-05', 'model': 'Avenger 220', 'price': 150000, 'payment_type': 'Finance', 'customer_name': 'Dinesh Kharde', 'customer_id': 6},
    {'id': 77, 'date': '2024-11-08', 'model': 'Dominar 400', 'price': 220000, 'payment_type': 'Finance', 'customer_name': 'Santosh Mane', 'customer_id': 7},
    {'id': 78, 'date': '2024-11-10', 'model': 'NS 200', 'price': 145000, 'payment_type': 'Finance', 'customer_name': 'Nitin Wagh', 'customer_id': 8},
    {'id': 79, 'date': '2024-11-12', 'model': 'Pulsar 220', 'price': 145000, 'payment_type': 'Cash', 'customer_name': 'Amol Deshmukh', 'customer_id': 9},
    {'id': 80, 'date': '2024-11-14', 'model': 'Discover 150', 'price': 85000, 'payment_type': 'Cash', 'customer_name': 'Rahul Shinde', 'customer_id': 10},
    {'id': 81, 'date': '2024-11-16', 'model': 'Avenger 160', 'price': 120000, 'payment_type': 'Finance', 'customer_name': 'Rajesh Kumar', 'customer_id': 1},
    {'id': 82, 'date': '2024-11-18', 'model': 'NS 160', 'price': 145000, 'payment_type': 'Finance', 'customer_name': 'Suresh Patil', 'customer_id': 2},
    {'id': 83, 'date': '2024-11-20', 'model': 'Pulsar 200', 'price': 125000, 'payment_type': 'Cash', 'customer_name': 'Ajit Singh', 'customer_id': 3},
    {'id': 84, 'date': '2024-11-22', 'model': 'Dominar 250', 'price': 180000, 'payment_type': 'Finance', 'customer_name': 'Vikram Joshi', 'customer_id': 4},
    {'id': 85, 'date': '2024-11-25', 'model': 'Platina 125', 'price': 65000, 'payment_type': 'Cash', 'customer_name': 'Pravin More', 'customer_id': 5},
    {'id': 86, 'date': '2024-11-28', 'model': 'Discover 125', 'price': 85000, 'payment_type': 'Finance', 'customer_name': 'Dinesh Kharde', 'customer_id': 6},
    {'id': 87, 'date': '2024-12-02', 'model': 'Pulsar 150', 'price': 95000, 'payment_type': 'Cash', 'customer_name': 'Santosh Mane', 'customer_id': 7},
    {'id': 88, 'date': '2024-12-05', 'model': 'Avenger 220', 'price': 150000, 'payment_type': 'Finance', 'customer_name': 'Nitin Wagh', 'customer_id': 8},
    {'id': 89, 'date': '2024-12-08', 'model': 'NS 200', 'price': 145000, 'payment_type': 'Finance', 'customer_name': 'Amol Deshmukh', 'customer_id': 9},
    {'id': 90, 'date': '2024-12-10', 'model': 'Dominar 400', 'price': 220000, 'payment_type': 'Finance', 'customer_name': 'Rahul Shinde', 'customer_id': 10},
    {'id': 91, 'date': '2024-12-12', 'model': 'Pulsar 200', 'price': 125000, 'payment_type': 'Cash', 'customer_name': 'Rajesh Kumar', 'customer_id': 1},
    {'id': 92, 'date': '2024-12-14', 'model': 'Discover 150', 'price': 85000, 'payment_type': 'Cash', 'customer_name': 'Suresh Patil', 'customer_id': 2},
    {'id': 93, 'date': '2024-12-16', 'model': 'Avenger 160', 'price': 120000, 'payment_type': 'Finance', 'customer_name': 'Ajit Singh', 'customer_id': 3},
    {'id': 94, 'date': '2024-12-18', 'model': 'NS 160', 'price': 145000, 'payment_type': 'Finance', 'customer_name': 'Vikram Joshi', 'customer_id': 4},
    {'id': 95, 'date': '2024-12-20', 'model': 'Pulsar 180', 'price': 125000, 'payment_type': 'Cash', 'customer_name': 'Pravin More', 'customer_id': 5},
    {'id': 96, 'date': '2024-12-22', 'model': 'Dominar 250', 'price': 180000, 'payment_type': 'Finance', 'customer_name': 'Dinesh Kharde', 'customer_id': 6},
    {'id': 97, 'date': '2024-12-24', 'model': 'Platina 125', 'price': 65000, 'payment_type': 'Cash', 'customer_name': 'Santosh Mane', 'customer_id': 7},
    {'id': 98, 'date': '2024-12-26', 'model': 'Discover 125', 'price': 85000, 'payment_type': 'Finance', 'customer_name': 'Nitin Wagh', 'customer_id': 8},
    {'id': 99, 'date': '2024-12-28', 'model': 'Pulsar 125', 'price': 95000, 'payment_type': 'Cash', 'customer_name': 'Amol Deshmukh', 'customer_id': 9},
    {'id': 100, 'date': '2024-12-30', 'model': 'Avenger 220', 'price': 150000, 'payment_type': 'Finance', 'customer_name': 'Rahul Shinde', 'customer_id': 10},
]

# Dummy campaigns
campaigns = [
    {'id': 1, 'campaign_name': 'New Year Bonanza 2024', 'start_date': '2024-01-01', 'end_date': '2024-01-31', 'leads': 150, 'conversions': 25},
    {'id': 2, 'campaign_name': 'Summer Fest', 'start_date': '2024-04-01', 'end_date': '2024-05-31', 'leads': 200, 'conversions': 45},
    {'id': 3, 'campaign_name': 'Monsoon Offer', 'start_date': '2024-07-01', 'end_date': '2024-08-31', 'leads': 180, 'conversions': 30},
    {'id': 4, 'campaign_name': 'Diwali Dhamaka', 'start_date': '2024-10-15', 'end_date': '2024-11-15', 'leads': 300, 'conversions': 75},
    {'id': 5, 'campaign_name': 'Year End Sale', 'start_date': '2024-12-01', 'end_date': '2024-12-31', 'leads': 250, 'conversions': 60}
]

# ==================== ROUTES ====================

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/sales')
def sales_page():
    return render_template('sales.html')

@app.route('/customers')
def customers_page():
    return render_template('customers.html')

@app.route('/marketing')
def marketing_page():
    return render_template('marketing.html')

@app.route('/analytics')
def analytics_page():
    return render_template('analytics.html')

@app.route('/login')
def login_page():
    return render_template('login.html')

# ==================== API ENDPOINTS ====================

@app.route('/api/dashboard', methods=['GET'])
def get_dashboard():
    try:
        current_year = 2024
        current_month = 12
        
        monthly_sales = [s for s in sales if datetime.strptime(s['date'], '%Y-%m-%d').month == current_month and datetime.strptime(s['date'], '%Y-%m-%d').year == current_year]
        
        total_monthly_sales = len(monthly_sales)
        total_revenue = sum(sale['price'] for sale in monthly_sales)
        
        prev_month = 11
        prev_month_sales = [s for s in sales if datetime.strptime(s['date'], '%Y-%m-%d').month == prev_month and datetime.strptime(s['date'], '%Y-%m-%d').year == current_year]
        prev_revenue = sum(sale['price'] for sale in prev_month_sales)
        
        if prev_revenue > 0:
            growth = ((total_revenue - prev_revenue) / prev_revenue) * 100
        else:
            growth = 0
            
        models = {}
        for sale in monthly_sales:
            models[sale['model']] = models.get(sale['model'], 0) + 1
        
        best_model = max(models, key=models.get) if models else "N/A"
        
        if best_model == "N/A":
            all_models = {}
            for sale in sales:
                all_models[sale['model']] = all_models.get(sale['model'], 0) + 1
            best_model = max(all_models, key=all_models.get) if all_models else "N/A"
        
        seasonal_data = []
        for i in range(5, -1, -1):
            month = current_month - i
            if month <= 0:
                month += 12
            
            month_sales = [s for s in sales if datetime.strptime(s['date'], '%Y-%m-%d').month == month and datetime.strptime(s['date'], '%Y-%m-%d').year == current_year]
            
            seasonal_data.append({
                'month': datetime(current_year, month, 1).strftime('%b'),
                'sales': len(month_sales),
                'revenue': sum(s['price'] for s in month_sales)
            })
        
        return jsonify({
            'success': True,
            'data': {
                'total_monthly_sales': total_monthly_sales,
                'total_revenue': total_revenue,
                'growth': round(growth, 2),
                'best_model': best_model,
                'seasonal_data': seasonal_data
            }
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/sales', methods=['GET'])
def get_sales():
    try:
        sorted_sales = sorted(sales, key=lambda x: x['date'], reverse=True)
        return jsonify({'success': True, 'data': sorted_sales})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/add-sale', methods=['POST'])
def add_sale():
    try:
        data = request.json
        new_id = len(sales) + 1
        new_sale = {
            'id': new_id,
            'date': data['date'],
            'model': data['model'],
            'price': float(data['price']),
            'payment_type': data['payment_type'],
            'customer_name': data.get('customer_name', 'Walk-in Customer'),
            'customer_id': None
        }
        sales.append(new_sale)
        return jsonify({'success': True, 'message': 'Sale added successfully!'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/monthly-sales', methods=['GET'])
def get_monthly_sales():
    try:
        monthly_data = {}
        for sale in sales:
            month_key = sale['date'][:7]
            if month_key not in monthly_data:
                monthly_data[month_key] = {'sales': 0, 'revenue': 0}
            monthly_data[month_key]['sales'] += 1
            monthly_data[month_key]['revenue'] += sale['price']
        return jsonify({'success': True, 'data': monthly_data})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/model-wise-sales', methods=['GET'])
def get_model_wise_sales():
    try:
        model_data = {}
        for sale in sales:
            if sale['model'] not in model_data:
                model_data[sale['model']] = {'count': 0, 'revenue': 0}
            model_data[sale['model']]['count'] += 1
            model_data[sale['model']]['revenue'] += sale['price']
        return jsonify({'success': True, 'data': model_data})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/customers', methods=['GET'])
def get_customers():
    try:
        return jsonify({'success': True, 'data': customers})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/add-customer', methods=['POST'])
def add_customer():
    try:
        data = request.json
        new_id = len(customers) + 1
        new_customer = {
            'id': new_id,
            'name': data['name'],
            'phone': data['phone'],
            'village': data.get('village', ''),
            'followup_status': data.get('followup_status', 'Pending'),
            'service_reminder': data.get('service_reminder'),
            'created_at': datetime.now().strftime('%Y-%m-%d')
        }
        customers.append(new_customer)
        return jsonify({'success': True, 'message': 'Customer added successfully!'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/update-customer/<int:id>', methods=['PUT'])
def update_customer(id):
    try:
        data = request.json
        for customer in customers:
            if customer['id'] == id:
                customer['name'] = data.get('name', customer['name'])
                customer['phone'] = data.get('phone', customer['phone'])
                customer['village'] = data.get('village', customer['village'])
                customer['followup_status'] = data.get('followup_status', customer['followup_status'])
                customer['service_reminder'] = data.get('service_reminder', customer.get('service_reminder'))
                break
        return jsonify({'success': True, 'message': 'Customer updated successfully!'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/campaigns', methods=['GET'])
def get_campaigns():
    try:
        campaign_data = []
        for c in campaigns:
            campaign_data.append({
                'id': c['id'],
                'campaign_name': c['campaign_name'],
                'start_date': c['start_date'],
                'end_date': c['end_date'],
                'leads': c['leads'],
                'conversions': c['conversions'],
                'conversion_rate': round((c['conversions'] / c['leads'] * 100) if c['leads'] > 0 else 0, 2)
            })
        return jsonify({'success': True, 'data': campaign_data})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/add-campaign', methods=['POST'])
def add_campaign():
    try:
        data = request.json
        new_id = len(campaigns) + 1
        new_campaign = {
            'id': new_id,
            'campaign_name': data['campaign_name'],
            'start_date': data['start_date'],
            'end_date': data['end_date'],
            'leads': data.get('leads', 0),
            'conversions': data.get('conversions', 0)
        }
        campaigns.append(new_campaign)
        return jsonify({'success': True, 'message': 'Campaign added successfully!'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/update-campaign/<int:id>', methods=['PUT'])
def update_campaign(id):
    try:
        data = request.json
        for campaign in campaigns:
            if campaign['id'] == id:
                campaign['leads'] = data.get('leads', campaign['leads'])
                campaign['conversions'] = data.get('conversions', campaign['conversions'])
                break
        return jsonify({'success': True, 'message': 'Campaign updated successfully!'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/analytics', methods=['GET'])
def get_analytics():
    try:
        model_data = {}
        for sale in sales:
            if sale['model'] not in model_data:
                model_data[sale['model']] = {'count': 0, 'revenue': 0}
            model_data[sale['model']]['count'] += 1
            model_data[sale['model']]['revenue'] += sale['price']
        
        monthly_data = {}
        for sale in sales:
            month_key = sale['date'][:7]
            if month_key not in monthly_data:
                monthly_data[month_key] = {'sales': 0, 'revenue': 0}
            monthly_data[month_key]['sales'] += 1
            monthly_data[month_key]['revenue'] += sale['price']
        
        seasonal_data = {'Winter': 0, 'Summer': 0, 'Monsoon': 0, 'Festive': 0}
        for sale in sales:
            month = int(sale['date'].split('-')[1])
            if month in [12, 1, 2]:
                seasonal_data['Winter'] += sale['price']
            elif month in [3, 4, 5]:
                seasonal_data['Summer'] += sale['price']
            elif month in [6, 7, 8, 9]:
                seasonal_data['Monsoon'] += sale['price']
            else:
                seasonal_data['Festive'] += sale['price']
        
        return jsonify({
            'success': True,
            'data': {
                'model_wise': model_data,
                'monthly': monthly_data,
                'seasonal': seasonal_data
            }
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/login', methods=['POST'])
def login():
    try:
        data = request.json
        print(f"Received login data: {data}")  # Debug print
        username = data.get('username')
        password = data.get('password')
        
        print(f"Username: {username}, Password: {password}")  # Debug print
        
        # Fixed credentials: username = aditi123, password = admin123
        if username == "aditi123" and password == "admin123":
            session['admin'] = True
            session['username'] = username
            print("Login successful!")  # Debug print
            return jsonify({'success': True, 'message': 'Login successful!', 'username': username})
        else:
            print("Invalid credentials")  # Debug print
            return jsonify({'success': False, 'error': 'Invalid credentials'})
    except Exception as e:
        print(f"Login error: {str(e)}")  # Debug print
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/get-user', methods=['GET'])
def get_user():
    try:
        username = session.get('username')
        if username:
            return jsonify({'success': True, 'username': username})
        else:
            return jsonify({'success': False, 'username': None})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/api/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({'success': True, 'message': 'Logged out successfully!'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
