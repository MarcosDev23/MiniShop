import sqlite3

conn = sqlite3.connect('database.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    preco REAL NOT NULL,
    imagem TEXT NOT NULL
)
''')

cursor.execute("DELETE FROM produtos")

produtos = [
    ("Teclado Gamer", 189.99, "teclado.png"),
    ("Mouse Sem Fio", 89.99, "mouse.png"),
    ("Monitor 4K", 499.00, "monitor.png"),
]

cursor.executemany(
    "INSERT INTO produtos (nome, preco, imagem) VALUES (?, ?, ?)",
    produtos
)

conn.commit()
conn.close()

print("Banco de dados inicializado e produtos inseridos.")