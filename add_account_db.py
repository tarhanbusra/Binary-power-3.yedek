import sqlite3
from datetime import datetime

def add_account():
    try:
        conn = sqlite3.connect('accounts.db')
        cursor = conn.cursor()
        
        # Önce ID 1'i temizle
        cursor.execute("DELETE FROM accounts WHERE id = 1")
        
        # Yeni kullanıcı bilgileri
        user_id = 1
        name = "Salih"
        phone = "3039002"
        balance = 210.0
        created_at = datetime.now().isoformat()
        
        # Kullanıcıyı ekle
        cursor.execute("""
            INSERT INTO accounts (id, name, phone, created_at, balance) 
            VALUES (?, ?, ?, ?, ?)
        """, (user_id, name, phone, created_at, balance))
            
        conn.commit()
        print(f"Kullanıcı başarıyla oluşturuldu:\nID: {user_id}\nİsim: {name}\nTelefon: {phone}\nBakiye: {balance}")
            
    except sqlite3.Error as e:
        print(f"Bir hata oluştu: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    add_account()