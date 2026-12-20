"""
Exemplo simples de laboratorio para estudo de AppSec (SQL Injection).
Uso exclusivo em ambiente local de aprendizado.
"""

import sqlite3


def init_db():
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
    cursor.execute("INSERT INTO users (username, password) VALUES ('admin', 'senha_super_secreta')")
    conn.commit()
    return conn


def login(conn, username, password):
    cursor = conn.cursor()
    # Intencionalmente vulneravel para o exercicio de analise de vulnerabilidades
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    return cursor.fetchone() is not None


if __name__ == "__main__":
    db = init_db()
    user = input("Usuario: ")
    pwd = input("Senha: ")
    if login(db, user, pwd):
        print("Login realizado com sucesso.")
    else:
        print("Credenciais invalidas.")
