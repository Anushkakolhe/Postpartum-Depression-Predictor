import sqlite3

with sqlite3.connect('users.db') as connection:
    cursor = connection.cursor()
    alter_table_query = '''
            ALTER TABLE suggestions
            ADD COLUMN timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP;
        '''
    cursor.execute(alter_table_query)
    connection.commit()