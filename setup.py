"""Database setup script"""
import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

try:
    conn = psycopg2.connect(
        host="localhost",
        user="postgres", 
        password="Sunil123",
        database="postgres"
    )
    conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
    
    cursor = conn.cursor()
    cursor.execute("SELECT 1 FROM pg_database WHERE datname = 'emaildb'")
    
    if not cursor.fetchone():
        cursor.execute('CREATE DATABASE emaildb')
        print("✅ Database created")
    else:
        print("✅ Database exists")
    
    cursor.close()
    conn.close()
    print("🎉 Setup complete!")
    
except Exception as e:
    print(f"❌ Error: {e}")
