from src.database.manager import DatabaseManager

manager = DatabaseManager()

manager.create_database()

manager.create_tables()

print()

print("=" * 60)
print("TABLE CREATION SUCCESSFUL")
print("=" * 60)