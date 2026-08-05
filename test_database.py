from src.database.connection import DatabaseConnection

db = DatabaseConnection()

connection = db.connect()

print()

print("=" * 60)
print("CONNECTION SUCCESSFUL")
print("=" * 60)

print(connection)

connection.close()

print("\nConnection closed successfully.")
