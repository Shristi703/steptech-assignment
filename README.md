# StepTech Assignment

## Setup Instructions

1. Install Python
2. Install Flask:
   pip install flask
3. Install MySQL
4. Run the application:
   python app.py

## Database Schema

Database Name: users

Table: users

Columns:
- id
- name
- email
- role

## SQL Queries

### Insert User
INSERT INTO users (name, email, role)
VALUES ('John Doe', 'john@example.com', 'Developer');

### Get All Users
SELECT * FROM users;

### Get User By ID
SELECT * FROM users WHERE id = 1;

## Git Workflow

- Created repository
- Created branch: steptech_assignment
- Added commits
- Pushed code to GitHub
- Created pull request
