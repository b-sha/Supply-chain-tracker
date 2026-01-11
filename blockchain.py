import hashlib
import datetime
import sqlite3

class Blockchain:
    def __init__(self):
        self.chain = []
        self.init_db()
        self.load_chain_db()

    # Initialize SQLite database
    def init_db(self):
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        # Blockchain table
        c.execute('''
            CREATE TABLE IF NOT EXISTS blocks (
                block_index INTEGER PRIMARY KEY,
                product_id TEXT NOT NULL,
                location TEXT NOT NULL,
                status TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                previous_hash TEXT NOT NULL,
                updated_by TEXT NOT NULL,
                hash TEXT NOT NULL
            )
        ''')
        # Users table
        c.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                role TEXT NOT NULL
            )
        ''')
        conn.commit()
        conn.close()

    # Create genesis block
    def create_genesis_block(self):
        if len(self.chain) == 0:
            self.create_block('GENESIS', 'N/A', 'Created', previous_hash='0', updated_by='SYSTEM')

    # Create a new block
    def create_block(self, product_id, location, status, previous_hash, updated_by='Unknown'):
        block_index = len(self.chain) + 1
        timestamp = str(datetime.datetime.now())
        block_data = f"{block_index}{product_id}{location}{status}{timestamp}{previous_hash}{updated_by}"
        hash_value = hashlib.sha256(block_data.encode()).hexdigest()

        block = {
            'block_index': block_index,
            'product_id': product_id,
            'location': location,
            'status': status,
            'timestamp': timestamp,
            'previous_hash': previous_hash,
            'updated_by': updated_by,
            'hash': hash_value
        }

        self.chain.append(block)
        self.save_block_db(block)
        return block

    # Save block to SQLite
    def save_block_db(self, block):
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute('''
            INSERT INTO blocks (block_index, product_id, location, status, timestamp, previous_hash, updated_by, hash)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            block['block_index'], block['product_id'], block['location'],
            block['status'], block['timestamp'], block['previous_hash'], block['updated_by'], block['hash']
        ))
        conn.commit()
        conn.close()

    # Load chain from SQLite
    def load_chain_db(self):
        conn = sqlite3.connect('database.db')
        c = conn.cursor()
        c.execute("SELECT * FROM blocks ORDER BY block_index")
        rows = c.fetchall()
        self.chain = []
        for row in rows:
            block = {
                'block_index': row[0],
                'product_id': row[1],
                'location': row[2],
                'status': row[3],
                'timestamp': row[4],
                'previous_hash': row[5],
                'updated_by': row[6],
                'hash': row[7]
            }
            self.chain.append(block)
        conn.close()
        if len(self.chain) == 0:
            self.create_genesis_block()

    # Get full chain
    def get_chain(self):
        return self.chain

    # Check if blockchain is valid
    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i-1]
            if current['previous_hash'] != previous['hash']:
                return False
            block_data = f"{current['block_index']}{current['product_id']}{current['location']}{current['status']}{current['timestamp']}{current['previous_hash']}{current['updated_by']}"
            if hashlib.sha256(block_data.encode()).hexdigest() != current['hash']:
                return False
        return True

