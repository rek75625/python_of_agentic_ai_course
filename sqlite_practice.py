import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)
create_db = """
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
"""
cur.execute(create_db)

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara","Abu"]
scores = [120, 95, 150, 90, 85, 80,75]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

# cur.execute("SELECT * FROM players")
# for row in cur.fetchall():
#     print(row[0:3])
# cur.execute("SELECT COUNT(*) FROM players where score > 90")
name = input("Enter name plese: ")
cur.execute("SELECT id,name FROM players WHERE name = ? ",(name,))
count = cur.fetchone()[1]
print(count)
# for id,name, score in cur.fetchall():
#     print(id," is the id of ",name, "has", score, "points")

con.close()
import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)
create_db = """
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
"""
cur.execute(create_db)

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara","Abu"]
scores = [120, 95, 150, 90, 85, 80,75]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

# cur.execute("SELECT * FROM players")
# for row in cur.fetchall():
#     print(row[0:3])
# cur.execute("SELECT COUNT(*) FROM players where score > 90")
name = input("Enter name plese: ")
cur.execute("SELECT id,name FROM players WHERE name = ? ",(name,))
count = cur.fetchone()[1]
print(count)
# for id,name, score in cur.fetchall():
#     print(id," is the id of ",name, "has", score, "points")

con.close()
import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)
create_db = """
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
"""
cur.execute(create_db)

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara","Abu"]
scores = [120, 95, 150, 90, 85, 80,75]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

# cur.execute("SELECT * FROM players")
# for row in cur.fetchall():
#     print(row[0:3])
# cur.execute("SELECT COUNT(*) FROM players where score > 90")
name = input("Enter name plese: ")
cur.execute("SELECT id,name FROM players WHERE name = ? ",(name,))
count = cur.fetchone()[1]
print(count)
# for id,name, score in cur.fetchall():
#     print(id," is the id of ",name, "has", score, "points")

con.close()
import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)
create_db = """
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
"""
cur.execute(create_db)

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara","Abu"]
scores = [120, 95, 150, 90, 85, 80,75]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

# cur.execute("SELECT * FROM players")
# for row in cur.fetchall():
#     print(row[0:3])
# cur.execute("SELECT COUNT(*) FROM players where score > 90")
name = input("Enter name plese: ")
cur.execute("SELECT id,name FROM players WHERE name = ? ",(name,))
count = cur.fetchone()[1]
print(count)
# for id,name, score in cur.fetchall():
#     print(id," is the id of ",name, "has", score, "points")

con.close()
import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)
create_db = """
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
"""
cur.execute(create_db)

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara","Abu"]
scores = [120, 95, 150, 90, 85, 80,75]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

# cur.execute("SELECT * FROM players")
# for row in cur.fetchall():
#     print(row[0:3])
# cur.execute("SELECT COUNT(*) FROM players where score > 90")
name = input("Enter name plese: ")
cur.execute("SELECT id,name FROM players WHERE name = ? ",(name,))
count = cur.fetchone()[1]
print(count)
# for id,name, score in cur.fetchall():
#     print(id," is the id of ",name, "has", score, "points")

con.close()
import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)
create_db = """
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
"""
cur.execute(create_db)

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara","Abu"]
scores = [120, 95, 150, 90, 85, 80,75]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

# cur.execute("SELECT * FROM players")
# for row in cur.fetchall():
#     print(row[0:3])
# cur.execute("SELECT COUNT(*) FROM players where score > 90")
name = input("Enter name plese: ")
cur.execute("SELECT id,name FROM players WHERE name = ? ",(name,))
count = cur.fetchone()[1]
print(count)
# for id,name, score in cur.fetchall():
#     print(id," is the id of ",name, "has", score, "points")

con.close()
import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)
create_db = """
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
"""
cur.execute(create_db)

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara","Abu"]
scores = [120, 95, 150, 90, 85, 80,75]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

# cur.execute("SELECT * FROM players")
# for row in cur.fetchall():
#     print(row[0:3])
# cur.execute("SELECT COUNT(*) FROM players where score > 90")
name = input("Enter name plese: ")
cur.execute("SELECT id,name FROM players WHERE name = ? ",(name,))
count = cur.fetchone()[1]
print(count)
# for id,name, score in cur.fetchall():
#     print(id," is the id of ",name, "has", score, "points")

con.close()
import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)
create_db = """
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
"""
cur.execute(create_db)

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara","Abu"]
scores = [120, 95, 150, 90, 85, 80,75]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

# cur.execute("SELECT * FROM players")
# for row in cur.fetchall():
#     print(row[0:3])
# cur.execute("SELECT COUNT(*) FROM players where score > 90")
name = input("Enter name plese: ")
cur.execute("SELECT id,name FROM players WHERE name = ? ",(name,))
count = cur.fetchone()[1]
print(count)
# for id,name, score in cur.fetchall():
#     print(id," is the id of ",name, "has", score, "points")

con.close()
import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)
create_db = """
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
"""
cur.execute(create_db)

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara","Abu"]
scores = [120, 95, 150, 90, 85, 80,75]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

# cur.execute("SELECT * FROM players")
# for row in cur.fetchall():
#     print(row[0:3])
# cur.execute("SELECT COUNT(*) FROM players where score > 90")
name = input("Enter name plese: ")
cur.execute("SELECT id,name FROM players WHERE name = ? ",(name,))
count = cur.fetchone()[1]
print(count)
# for id,name, score in cur.fetchall():
#     print(id," is the id of ",name, "has", score, "points")

con.close()
import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)
create_db = """
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
"""
cur.execute(create_db)

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara","Abu"]
scores = [120, 95, 150, 90, 85, 80,75]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

# cur.execute("SELECT * FROM players")
# for row in cur.fetchall():
#     print(row[0:3])
# cur.execute("SELECT COUNT(*) FROM players where score > 90")
name = input("Enter name plese: ")
cur.execute("SELECT id,name FROM players WHERE name = ? ",(name,))
count = cur.fetchone()[1]
print(count)
# for id,name, score in cur.fetchall():
#     print(id," is the id of ",name, "has", score, "points")

con.close()
import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)
create_db = """
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
"""
cur.execute(create_db)

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara","Abu"]
scores = [120, 95, 150, 90, 85, 80,75]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

# cur.execute("SELECT * FROM players")
# for row in cur.fetchall():
#     print(row[0:3])
# cur.execute("SELECT COUNT(*) FROM players where score > 90")
name = input("Enter name plese: ")
cur.execute("SELECT id,name FROM players WHERE name = ? ",(name,))
count = cur.fetchone()[1]
print(count)
# for id,name, score in cur.fetchall():
#     print(id," is the id of ",name, "has", score, "points")

con.close()
import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)
create_db = """
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
"""
cur.execute(create_db)

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara","Abu"]
scores = [120, 95, 150, 90, 85, 80,75]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

# cur.execute("SELECT * FROM players")
# for row in cur.fetchall():
#     print(row[0:3])
# cur.execute("SELECT COUNT(*) FROM players where score > 90")
name = input("Enter name plese: ")
cur.execute("SELECT id,name FROM players WHERE name = ? ",(name,))
count = cur.fetchone()[1]
print(count)
# for id,name, score in cur.fetchall():
#     print(id," is the id of ",name, "has", score, "points")

con.close()
import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)
create_db = """
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
"""
cur.execute(create_db)

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara","Abu"]
scores = [120, 95, 150, 90, 85, 80,75]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

# cur.execute("SELECT * FROM players")
# for row in cur.fetchall():
#     print(row[0:3])
# cur.execute("SELECT COUNT(*) FROM players where score > 90")
name = input("Enter name plese: ")
cur.execute("SELECT id,name FROM players WHERE name = ? ",(name,))
count = cur.fetchone()[1]
print(count)
# for id,name, score in cur.fetchall():
#     print(id," is the id of ",name, "has", score, "points")

con.close()
import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)
create_db = """
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
"""
cur.execute(create_db)

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara","Abu"]
scores = [120, 95, 150, 90, 85, 80,75]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

# cur.execute("SELECT * FROM players")
# for row in cur.fetchall():
#     print(row[0:3])
# cur.execute("SELECT COUNT(*) FROM players where score > 90")
name = input("Enter name plese: ")
cur.execute("SELECT id,name FROM players WHERE name = ? ",(name,))
count = cur.fetchone()[1]
print(count)
# for id,name, score in cur.fetchall():
#     print(id," is the id of ",name, "has", score, "points")

con.close()
import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)
create_db = """
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
"""
cur.execute(create_db)

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara","Abu"]
scores = [120, 95, 150, 90, 85, 80,75]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

# cur.execute("SELECT * FROM players")
# for row in cur.fetchall():
#     print(row[0:3])
# cur.execute("SELECT COUNT(*) FROM players where score > 90")
name = input("Enter name plese: ")
cur.execute("SELECT id,name FROM players WHERE name = ? ",(name,))
count = cur.fetchone()[1]
print(count)
# for id,name, score in cur.fetchall():
#     print(id," is the id of ",name, "has", score, "points")

con.close()
import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)
create_db = """
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
"""
cur.execute(create_db)

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara","Abu"]
scores = [120, 95, 150, 90, 85, 80,75]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

# cur.execute("SELECT * FROM players")
# for row in cur.fetchall():
#     print(row[0:3])
# cur.execute("SELECT COUNT(*) FROM players where score > 90")
name = input("Enter name plese: ")
cur.execute("SELECT id,name FROM players WHERE name = ? ",(name,))
count = cur.fetchone()[1]
print(count)
# for id,name, score in cur.fetchall():
#     print(id," is the id of ",name, "has", score, "points")

con.close()
import sqlite3

con = sqlite3.connect(":memory:")
cur = con.cursor()

# cur.execute("""
#             CREATE TABLE players
#             (name TEXT, score INTEGER)
#             """)

# cur.execute("""
#   CREATE TABLE IF NOT EXISTS players
#   (name TEXT, score INTEGER)
# """)
create_db = """
    CREATE TABLE players (
        id INTEGER PRIMARY KEY,
        name TEXT,
        score INTEGER
    )
"""
cur.execute(create_db)

# Insert records
# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ali', 90)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Ahmed', 85)
# """)

# cur.execute("""
#     INSERT INTO players (name, score)
#     VALUES ('Sara', 95)
# """)

# cur.execute("""
#     INSERT INTO players
#     VALUES (NULL, 'Emil', 120),
#            (NULL, 'Tobias', 95),
#            (NULL, 'Linus', 150)
# """)

names = ["Emil", "Tobias", "Linus", "Ali", "Ahmad", "Sara","Abu"]
scores = [120, 95, 150, 90, 85, 80,75]
players = [(None,name, score) for name, score in zip(names,scores)]

sql = """ 
      INSERT INTO players VALUES (?, ?, ?) 
      """
cur.executemany(
    sql,
    # [(None, name, score) for name, score in zip(names, scores)]
    players
)

con.commit()

# cur.execute("""
#   SELECT name FROM sqlite_master
# """)

# cur.execute("SELECT * FROM players")
# for row in cur.fetchall():
#     print(row[0:3])
# cur.execute("SELECT COUNT(*) FROM players where score > 90")
name = input("Enter name plese: ")
cur.execute("SELECT id,name FROM players WHERE name = ? ",(name,))
count = cur.fetchone()[1]
print(count)
# for id,name, score in cur.fetchall():
#     print(id," is the id of ",name, "has", score, "points")

con.close()
