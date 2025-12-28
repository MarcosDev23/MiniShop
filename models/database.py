import sqlite3

DATABASE = 'database.db'

def get_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def get_all_products():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produtos")
    rows = cursor.fetchall()

    conn.close()
    return rows

def get_product_by_id(product_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produtos WHERE id = ?", (product_id,))
    product = cursor.fetchone()

    conn.close()
    return product

def create_product(nome, preco, imagem):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO produtos (nome, preco, imagem) VALUES (?, ?, ?)", 
                   (nome, preco, imagem))
    conn.commit()

    conn.close()
    
def update_product(product_id, nome, preco, imagem):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("UPDATE produtos SET nome = ?, preco = ?, imagem = ? WHERE id = ?", 
                   (nome, preco, imagem, product_id))
    conn.commit()

    conn.close()

def delete_product(product_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM produtos WHERE id = ?", (product_id,))
    conn.commit()

    conn.close()



