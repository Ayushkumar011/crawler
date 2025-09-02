import sqlite3

def create_connection():
    """Create a database connection to the SQLite database."""
    conn = None
    try:
        conn = sqlite3.connect('products.db')
        return conn
    except sqlite3.Error as e:
        print(e)
    return conn

def create_table(conn):
    """Create a table from the create_table_sql statement."""
    try:
        c = conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                price TEXT NOT NULL,
                link TEXT NOT NULL UNIQUE,
                description TEXT,
                seller_name TEXT,
                location TEXT,
                deal_status TEXT DEFAULT 'pending' NOT NULL
            );
        """)
    except sqlite3.Error as e:
        print(e)

def insert_product(conn, product):
    """
    Create a new product into the products table
    """
    sql = ''' INSERT OR IGNORE INTO products(title,price,link,description,seller_name,location)
              VALUES(?,?,?,?,?,?) '''
    cur = conn.cursor()
    cur.execute(sql, (product.get('title'), product.get('price'), product.get('link'), product.get('description'), product.get('seller_name'), product.get('location')))
    conn.commit()
    return cur.lastrowid

def get_all_products(conn, sort_by=None, sort_order='ASC'):
    """
    Query all rows in the products table
    """
    cur = conn.cursor()
    query = "SELECT * FROM products"
    if sort_by in ['price', 'location']:
        query += f" ORDER BY {sort_by} {sort_order}"
    cur.execute(query)
    rows = cur.fetchall()
    return rows

def update_deal_status(conn, product_id, status):
    """
    Update the deal_status of a product
    """
    sql = ''' UPDATE products
              SET deal_status = ?
              WHERE id = ?'''
    cur = conn.cursor()
    cur.execute(sql, (status, product_id))
    conn.commit()

def main():
    conn = create_connection()
    if conn is not None:
        create_table(conn)
        conn.close()
    else:
        print("Error! cannot create the database connection.")

if __name__ == '__main__':
    main()
