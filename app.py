import os
import pymysql
from pymysql import err 
from flask import Flask, render_template, request, redirect, flash
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

app = Flask(__name__)
app.secret_key = 'tu_clave_secreta_segura'

# --- CONFIGURACIÓN MYSQL ---
def get_db_connection():
    try:
        conn = pymysql.connect(
            host=os.getenv('DB_HOST'),
            user=os.getenv('DB_USER'),
            password=os.getenv('DB_PASSWORD'),
            database=os.getenv('DB_NAME'),
        )
        return conn
    except Exception as e:
        print(f"Error conectando a la BD: {e}")
        return None

@app.route('/', methods=('GET', 'POST'))
def index():
    if request.method == 'POST':
        nombre = request.form['nombre']
        email = request.form['email']
        telefono = request.form['telefono']
        interes = request.form['interes']

        if not nombre or not email:
            flash('El nombre y el correo son obligatorios.')
        else:
            conn = get_db_connection()
            if conn:
                try:
                    cur = conn.cursor()
                    
                    cur.execute(
                        "INSERT INTO leads (nombre_completo, email, telefono, interes) VALUES (%s, %s, %s, %s)",
                        (nombre, email, telefono, interes)
                    )
                    conn.commit()
                    cur.close()
                    conn.close()
                    flash('¡Lead registrado exitosamente!')
                
                except pymysql.err.IntegrityError:
                    conn.rollback()
                    flash('Error: El correo electrónico ya está registrado.')
                except Exception as e:
                    conn.rollback()
                    flash(f'Ocurrió un error: {e}')
            else:
                flash('Error de conexión con la base de datos.')

    return render_template('index.html')

@app.route('/health')
def health():
    return "OK", 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)