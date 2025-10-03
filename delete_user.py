import sqlite3

def delete_user(user_id):
    try:
        conn = sqlite3.connect('accounts.db')
        cursor = conn.cursor()
        
        # Önce kullanıcı var mı kontrol edelim
        cursor.execute("SELECT id FROM accounts WHERE id = ?", (user_id,))
        user = cursor.fetchone()
        
        if user:
            cursor.execute("DELETE FROM accounts WHERE id = ?", (user_id,))
            conn.commit()
            print(f"ID'si {user_id} olan kullanıcı başarıyla silindi.")
        else:
            print(f"ID'si {user_id} olan kullanıcı bulunamadı.")
            
    except sqlite3.Error as e:
        print(f"Bir hata oluştu: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    delete_user(1)