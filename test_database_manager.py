from src.database.manager import DatabaseManager

manager = DatabaseManager()

print()

print("=" * 60)

print("¿The foundation exists.?")

print("=" * 60)

print(manager.database_exists())

print()

manager.create_database()

print()

print("=" * 60)

print("Final verification")

print("=" * 60)

print(manager.database_exists())