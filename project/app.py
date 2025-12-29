from flask import Flask, redirect, url_for, request, render_template
import sqlite3

app = Flask(__name__)

# --- FUNGSI DATABASE ---
def init_db():
    """Fungsi untuk membuat tabel jika belum ada saat aplikasi dijalankan"""
    conn = sqlite3.connect('database.db')
    # Membuat tabel 'users' dengan kolom 'id' dan 'name'
    conn.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT)')
    conn.close()

def insert_user(name):
    """Menyimpan nama ke database"""
    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    cur.execute("INSERT INTO users (name) VALUES (?)", (name,))
    conn.commit()
    conn.close()

def get_all_users():
    """Mengambil semua data nama dari database untuk ditampilkan di list"""
    conn = sqlite3.connect('database.db')
    cur = conn.cursor()
    cur.execute("SELECT name FROM users ORDER BY id DESC")
    rows = cur.fetchall()
    conn.close()
    return rows

# Jalankan inisialisasi database
init_db()

# --- ROUTES ---

@app.route('/')
def index():
    # Mengarahkan halaman utama langsung ke login
    return redirect(url_for('login'))

@app.route('/success/<name>')
def success(name):
    # Menggunakan render_template untuk tampilan yang lebih rapi
    # Anda perlu membuat file success.html di folder templates
    return f'<h1>Welcome {name}</h1><br><a href="/login">Back to Login</a>'

@app.route('/login', methods=['POST', 'GET'])
def login():
    if request.method == 'POST':
        # Mengambil data dari input 'nm' (sesuai kode asli Anda)
        user = request.form['nm']
        
        # --- PENAMBAHAN: Simpan ke Database ---
        if user: # Memastikan input tidak kosong
            insert_user(user)
            
        return redirect(url_for('success', name=user))
    else:
        # --- PENAMBAHAN: Ambil data dari database untuk ditampilkan di list ---
        all_names = get_all_users()
        # Melemparkan data 'all_names' ke login.html
        return render_template('login.html', names=all_names)

if __name__ == '__main__':
    app.run(debug=True)