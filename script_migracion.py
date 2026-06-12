import os
import sqlite3
from dotenv import load_dotenv
from supabase import create_client, Client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if not SUPABASE_URL or not SUPABASE_KEY:
    print("Error: No se encontraron SUPABASE_URL o SUPABASE_KEY en .env")
    exit(1)

supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

DB_NAME = "beyondquest.db"

def migrar_datos():
    if not os.path.exists(DB_NAME):
        print(f"Error: No se encontró la base de datos local {DB_NAME}")
        return

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT user_id, evaluaciones, codigo_guardado FROM user_data")
        rows = cursor.fetchall()
        print(f"Encontrados {len(rows)} usuarios en la base de datos local SQLite.")
        
        for row in rows:
            user_id = row[0]
            evaluaciones = row[1]
            codigo_guardado = row[2]
            
            try:
                # Comprobar si ya existe
                res = supabase.table('user_data').select('user_id').eq('user_id', user_id).execute()
                if not res.data or len(res.data) == 0:
                    supabase.table('user_data').insert({
                        'user_id': user_id,
                        'evaluaciones': evaluaciones,
                        'codigo_guardado': codigo_guardado
                    }).execute()
                    print(f"✅ Usuario {user_id} migrado correctamente.")
                else:
                    print(f"⚠️ Usuario {user_id} ya existe en Supabase. Omitiendo.")
            except Exception as e:
                print(f"❌ Error migrando al usuario {user_id}: {e}")
                
    except Exception as e:
        print(f"Error leyendo SQLite: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    print("Iniciando migración a Supabase...")
    migrar_datos()
    print("Migración finalizada.")
