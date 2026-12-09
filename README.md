
# Library Management System

A database-driven Library Management System built using Python, Object-Oriented Programming (OOP), and MySQL. The project aims to simplify library operations by managing books, members, and borrowing records through a structured and maintainable application.

## Project Overview

Managing library operations manually can lead to duplicate records, inaccurate book availability, and difficulty tracking borrowed books.

The goal of this project is to develop a reliable and organized system that digitizes essential library operations while applying real-world software engineering concepts.

The application uses Python OOP principles to organize business logic into separate classes and MySQL to store and manage library data persistently.

## Project Goals

- Build a structured, database-driven application using Python and MySQL.
- Apply OOP concepts such as classes, objects, encapsulation, and modular design.
- Maintain accurate records of books, library members, and borrowing activities.
- Manage book availability and borrowing history.
- Implement reliable CRUD operations.
- Improve data consistency through database relationships and validation.
- Develop clean, reusable, and maintainable code.

## Features

### Book Management
- Add new books.
- View all available book records.
- Search for books using Book ID.
- Update book prices.
- Delete book records.

### Member Management
- Register new library members.
- View all registered members.
- Search members using Member ID.
- Update member information.
- Delete member records.

### Borrowing Management
- Create borrowing records.
- Associate books with registered members.
- Store issue dates and borrowing status.
- View all borrowing records.

### Planned Features
- Return borrowed books.
- Automatically update book availability.
- Add stronger input validation and exception handling.
- Improve application navigation and user experience.

## Technologies Used

- **Programming Language:** Python
- **Database:** MySQL
- **Database Connector:** mysql-connector-python
- **Environment Variables:** python-dotenv
- **Development Environment:** Visual Studio Code
- **Version Control:** Git and GitHub

## Project Structure

```text
Library_Management_System/
│
├── main.py
├── library.py
├── dbhelper.py
├── book.py
├── member.py
├── borrow_record.py
├── test.py
├── .gitignore
└── README.md
```

## Database Design

The application uses a MySQL database named `library_db`.

The database contains three main tables:

| Table | Purpose |
|---|---|
| books | Stores book information and availability |
| members | Stores registered member details |
| borrow_records | Tracks book borrowing activities |

**Relationships:**
- A book can have multiple borrowing records over time.
- A member can have multiple borrowing records.
- Foreign keys connect borrowing records with books and members.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/coodingkiida/Library-Management-System.git
```

### 2. Navigate to the project directory

```bash
cd Library-Management-System
```

### 3. Install dependencies

```bash
pip install mysql-connector-python python-dotenv
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=library_db
```

### 5. Set up the database

Create a MySQL database named `library_db` and configure the required tables and relationships.

### 6. Run the application

```bash
python main.py
```

## Engineering Approach

This project follows a modular development approach:

- **Separation of Concerns:** Database operations, business logic, and data models are maintained in separate modules.
- **Object-Oriented Design:** Classes represent books, members, borrowing records, and library operations.
- **Database Integration:** MySQL provides persistent storage for application data.
- **Version Control:** Git and GitHub track development progress and code changes.

## Future Improvements

- Implement complete book return and availability management.
- Add transaction handling for critical database operations.
- Improve exception handling and input validation.
- Add automated unit testing.
- Develop a graphical or web-based user interface.
- Introduce authentication and role-based access control.

## Project Status

**Work in Progress (WIP)**

This project is actively being developed. New features, improvements, and optimizations will be added progressively.

## Author

**Om Prakash Sidram Bidve**

B.Tech – Computer Science and Engineering  
Specialization: Artificial Intelligence

GitHub: https://github.com/coodingkiida
