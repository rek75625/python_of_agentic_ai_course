# Full-Level Example: Core Engine (Raw SQL) + ORM (Declarative Models & Sessions)


def sqlalchemy_example():
    try:
        from sqlalchemy import Column, Float, Integer, String, create_engine, select, text
        from sqlalchemy.exc import SQLAlchemyError
        from sqlalchemy.orm import declarative_base, sessionmaker
    except ImportError:
        print("[SQLAlchemy] Library not installed. Run: pip install sqlalchemy")
        return

    # Database Connection URL format: "dialect+driver://username:password@host:port/database"
    # Examples:
    # - PostgreSQL: "postgresql+psycopg2://postgres:password123@localhost:5432/example_db"
    # - MySQL:      "mysql+mysqlconnector://root:password123@localhost:3306/example_db"
    # - In-Memory Demo (runs immediately without needing an external server running):
    DATABASE_URL = "sqlite:///:memory:"

    try:
        # Step 1: Create the SQLAlchemy Engine
        engine = create_engine(DATABASE_URL, echo=False)
        print(f"[SQLAlchemy] Engine created for: {engine.url}")

        # --- LEVEL A: SQLAlchemy Core (Executing Raw SQL safely with text()) ---
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 'Hello from SQLAlchemy Core!' AS greeting"))
            print("[SQLAlchemy Core]", result.scalar())

        # --- LEVEL B: SQLAlchemy ORM (Mapping Python Classes to Database Tables) ---
        Base = declarative_base()

        class Course(Base):
            __tablename__ = "courses"

            id = Column(Integer, primary_key=True, autoincrement=True)
            title = Column(String(100), nullable=False)
            instructor = Column(String(100), nullable=False)
            rating = Column(Float, default=5.0)

            def __repr__(self):
                return f"<Course(id={self.id}, title='{self.title}', rating={self.rating})>"

        # Create all tables defined on Base
        Base.metadata.create_all(engine)

        # Create a configured Session class
        Session = sessionmaker(bind=engine)

        # Use a Session to perform Pythonic CRUD operations
        with Session() as session:
            # 1. CREATE (Insert Python objects instead of writing SQL INSERT)
            c1 = Course(title="Agentic AI with Python", instructor="Alice", rating=4.9)
            c2 = Course(title="PostgreSQL Mastery", instructor="Bob", rating=4.8)
            session.add_all([c1, c2])
            session.commit()

            # 2. READ (Query using Python syntax)
            stmt = select(Course).where(Course.rating >= 4.8)
            courses = session.scalars(stmt).all()
            print("[SQLAlchemy ORM] Courses retrieved:")
            for course in courses:
                print("  ", course)

            # 3. UPDATE (Modify Python object attribute and commit)
            c1.rating = 5.0
            session.commit()
            print("[SQLAlchemy ORM] Updated rating:", c1)

            # 4. DELETE (Delete Python object and commit)
            session.delete(c2)
            session.commit()
            print("[SQLAlchemy ORM] Remaining courses:", session.scalars(select(Course)).all())

    except SQLAlchemyError as e:
        print(f"[SQLAlchemy] Error: {e}")


# ==========================================
# Run Examples
# ==========================================
if __name__ == "__main__":
    # Note: MySQL, PostgreSQL, and pyodbc require a live database server running locally.
    # Uncomment the ones you have running on your machine:
    # mysql_example()
    # postgresql_example()
    # pyodbc_example()

    # SQLAlchemy example runs immediately out-of-the-box (swap DATABASE_URL to PostgreSQL when ready):
    sqlalchemy_example()
