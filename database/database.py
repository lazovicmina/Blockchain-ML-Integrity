import sqlite3


DATABASE_NAME = "database/blockchain.db"


def get_connection():

    connection = sqlite3.connect(DATABASE_NAME)

    connection.row_factory = sqlite3.Row

    return connection


def create_tables():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS blockchain (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            dataset_name TEXT NOT NULL,

            dataset_hash TEXT NOT NULL,

            previous_hash TEXT NOT NULL,

            current_hash TEXT NOT NULL,

            timestamp TEXT NOT NULL

        )
    """)

    connection.commit()

    connection.close()


def save_block(block):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO blockchain
        (
            dataset_name,
            dataset_hash,
            previous_hash,
            current_hash,
            timestamp
        )
        VALUES (?, ?, ?, ?, ?)
    """, (
        block.dataset_name,
        block.dataset_hash,
        block.previous_hash,
        block.current_hash,
        str(block.timestamp)
    ))

    connection.commit()
    connection.close()


def get_all_blocks():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM blockchain
        ORDER BY id ASC
    """)

    blocks = cursor.fetchall()

    connection.close()

    return blocks


def get_block_by_dataset(dataset_name):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT *
        FROM blockchain
        WHERE dataset_name = ?
        ORDER BY id DESC
        LIMIT 1
    """, (dataset_name,))

    block = cursor.fetchone()

    connection.close()

    return block
