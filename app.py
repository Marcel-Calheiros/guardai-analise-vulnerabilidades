# app.py - EXEMPLO VULNERÁVEL SÓ PARA LABORATÓRIO
# Não usar em produção. Só para o agente analisar e corrigir.

import sqlite3

def login(usuario, senha):
    # VULNERÁVEL: monta o SQL juntando o que a pessoa digitou
    # Isso é SQL Injection: dado vira parte do comando
    conexao = sqlite3.connect("lab.db")
    cursor = conexao.cursor()
    query = "SELECT * FROM usuarios WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
    print("Query montada:", query)
    cursor.execute(query)
    resultado = cursor.fetchone()
    conexao.close()
    return resultado is not None

# Teste local, sem servidor e sem dado real
if __name__ == "__main__":
    print(login("admin", "1234"))
