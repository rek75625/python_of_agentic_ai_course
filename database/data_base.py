# Python SQL Connectors
# SQL Connectors are libraries that enable Python applications to connect to and interact with SQL databases.
# They act as a bridge, allowing Python code to execute SQL commands for tasks such as inserting, deleting,
# updating, and retrieving data from a SQL database.
# By using SQL connectors, developers can dynamically interact with databases while maintaining the original database structure.

# ==========================================
# Setting Up a SQL Connector
# ==========================================
# 1. Install the Connector:
#    - For MySQL:      pip install mysql-connector-python
#    - For PostgreSQL: pip install psycopg2-binary  (or pip install psycopg2)
#    - For pyodbc:     pip install pyodbc
#    - For SQLAlchemy: pip install sqlalchemy
#
# 2. Set Up the Database:
#    - Ensure the database server is running and accessible.
#    - Create or access an existing database.
#
# 3. Import the Connector Library:
#    - Use the appropriate Python module such as mysql.connector, psycopg2, pyodbc, or sqlalchemy.
#
# General Workflow:
# 1. Import the connector library.
# 2. Use the .connect() method (or create_engine() in SQLAlchemy) to establish a connection.
# 3. Create a cursor object to execute SQL queries (cursor.execute(), cursor.fetchall()).
# 4. Commit changes (connection.commit()) and close resources (cursor.close(), connection.close()).
# 5. Handle connection errors with try-except blocks.


# ==========================================
# 1. MySQL Connector (mysql-connector-python)
# ==========================================
# Basic to Intermediate Example: Connecting, Creating Table, Parameterized Insert, Update, Select & Delete
def mysql_example():
    try:
        import importlib

        mysql_connector = importlib.import_module("mysql.connector")
        Error = mysql_connector.Error
    except ImportError:
        print(
            "[MySQL] Library not installed. Run: pip install mysql-connector-python"
        )
        return

    connection = None
    cursor = None
    try:
        # Establish connection using .connect()
        connection = mysql_connector.connect(
            host="localhost",
            user="root",
            password="password123",
            database="example_db",
        )
        print("[MySQL] Connection established!")

        # Create a cursor object to execute SQL queries
        cursor = connection.cursor()

        # Level 1 (DDL): Create table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                role VARCHAR(50) NOT NULL
            )
        """)

        # Level 2 (DML - Parameterized Insert to prevent SQL Injection)
        insert_query = "INSERT INTO users (name, role) VALUES (%s, %s)"
        users_data = [("Alice", "Admin"), ("Bob", "Developer"), ("Charlie", "Analyst")]
        cursor.executemany(insert_query, users_data)
        connection.commit()  # Save changes to the database

        # Level 3 (DQL - Retrieving records with fetchall)
        cursor.execute("SELECT id, name, role FROM users")
        results = cursor.fetchall()
        print("[MySQL] All users:")
        for row in results:
            print("  ", row)

        # Level 4 (DML - Update & Delete)
        cursor.execute(
            "UPDATE users SET role = %s WHERE name = %s", ("Lead Developer", "Bob")
        )
        cursor.execute("DELETE FROM users WHERE name = %s", ("Charlie",))
        connection.commit()

    except Error as e:
        print(f"[MySQL] Database error: {e}")
    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()
            print("[MySQL] Connection closed.\n")


# ==========================================
# 2. PostgreSQL Connector (psycopg2)
# ==========================================
# PostgreSQL is an advanced open-source relational database. psycopg2 is the standard adapter for Python.
# Full-Level Example: Context Managers ('with'), DictCursor, Transactions, & CRUD Operations
def postgresql_example():
    try:
        import psycopg2
        from psycopg2 import OperationalError, sql
        from psycopg2.extras import RealDictCursor
    except ImportError:
        print("[PostgreSQL] Library not installed. Run: pip install psycopg2-binary")
        return

    conn = None
    try:
        # Establish connection to PostgreSQL
        conn = psycopg2.connect(
            host="localhost",
            port=5432,
            dbname="example_db",
            user="postgres",
            password="password123",
        )
        print("[PostgreSQL] Connection established!")

        # Using 'with' automatically commits on success or rolls back on error
        with conn:
            # Level 1 & 2: Standard Cursor for DDL & Parameterized Inserts
            with conn.cursor() as cursor:
                cursor.execute("""
                    CREATE TABLE IF NOT EXISTS employees (
                        emp_id SERIAL PRIMARY KEY,
                        full_name VARCHAR(100) NOT NULL,
                        department VARCHAR(50),
                        salary NUMERIC(10, 2)
                    )
                """)

                # Parameterized INSERT with RETURNING clause (PostgreSQL feature)
                cursor.execute(
                    """
                    INSERT INTO employees (full_name, department, salary)
                    VALUES (%s, %s, %s)
                    RETURNING emp_id;
                    """,
                    ("Sarah Connor", "AI Engineering", 125000.00),
                )
                new_id = cursor.fetchone()[0]
                print(f"[PostgreSQL] Inserted employee with ID: {new_id}")

            # Level 3: RealDictCursor (returns rows as Python dictionaries instead of tuples)
            with conn.cursor(cursor_factory=RealDictCursor) as dict_cursor:
                dict_cursor.execute(
                    "SELECT * FROM employees WHERE salary > %s", (100000,)
                )
                rows = dict_cursor.fetchall()
                print("[PostgreSQL] High earners (as dicts):")
                for row in rows:
                    print(f"   {row['full_name']} - {row['department']} (${row['salary']})")

            # Level 4: Update & Cleanup
            with conn.cursor() as cursor:
                cursor.execute(
                    "UPDATE employees SET salary = salary * 1.10 WHERE emp_id = %s",
                    (new_id,),
                )
                cursor.execute("DELETE FROM employees WHERE emp_id = %s", (new_id,))

    except OperationalError as e:
        print(f"[PostgreSQL] Connection failed: {e}")
    except Exception as e:
        print(f"[PostgreSQL] Query error: {e}")
    finally:
        if conn:
            conn.close()
            print("[PostgreSQL] Connection closed.\n")


# ==========================================
# 3. pyodbc Connector (ODBC-Compliant Databases)
# ==========================================
# pyodbc is a library in Python that provides a bridge between Python applications and
# ODBC-compliant databases (SQL Server, PostgreSQL, MySQL, Oracle, etc.), allowing efficient database operations.
# Full-Level Example: DSN-less Connection String, Parameterized '?' Placeholders, & Metadata Inspection
def pyodbc_example():
    try:
        import pyodbc
    except ImportError:
        print("[pyodbc] Library not installed. Run: pip install pyodbc")
        return

    # Check available ODBC drivers installed on the machine
    available_drivers = pyodbc.drivers()
    print("[pyodbc] Available ODBC drivers on system:", available_drivers)

    # Connection string for SQL Server (can also be adapted for PostgreSQL/MySQL ODBC drivers)
    conn_str = (
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=localhost;"
        "DATABASE=example_db;"
        "UID=sa;"
        "PWD=YourStrongPassword123;"
    )

    conn = None
    try:
        conn = pyodbc.connect(conn_str, timeout=5)
        cursor = conn.cursor()
        print("[pyodbc] Connection established!")

        # Level 1: Create Table (T-SQL syntax)
        cursor.execute("""
            IF OBJECT_ID('products', 'U') IS NULL
            CREATE TABLE products (
                product_id INT IDENTITY(1,1) PRIMARY KEY,
                product_name NVARCHAR(100),
                price DECIMAL(10, 2)
            )
        """)

        # Level 2: Insert using '?' placeholders (ODBC standard)
        cursor.execute(
            "INSERT INTO products (product_name, price) VALUES (?, ?)",
            ("Mechanical Keyboard", 149.99),
        )
        conn.commit()

        # Level 3: Fetch rows and access columns by attribute name (pyodbc Row feature)
        cursor.execute("SELECT product_id, product_name, price FROM products")
        for row in cursor.fetchall():
            print(f"[pyodbc] ID: {row.product_id} | {row.product_name}: ${row.price}")

        # Level 4: Update & Delete
        cursor.execute(
            "UPDATE products SET price = ? WHERE product_name = ?",
            (129.99, "Mechanical Keyboard"),
        )
        cursor.execute(
            "DELETE FROM products WHERE product_name = ?", ("Mechanical Keyboard",)
        )
        conn.commit()

    except pyodbc.Error as e:
        print(f"[pyodbc] ODBC Error: {e}")
    finally:
        if conn:
            conn.close()
            print("[pyodbc] Connection closed.\n")


# ==========================================
# 4. SQLAlchemy (SQL Toolkit & ORM)
# ==========================================
# SQLAlchemy is a flexible SQL toolkit and Object-Relational Mapping (ORM) library for Python,
# designed to enable efficient and Pythonic database interactions across any SQL backend
# (PostgreSQL, MySQL, SQLite, SQL Server) without changing your Python code.


