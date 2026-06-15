import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import database

def sync_all():
    print("Leyendo evaluaciones.json local...")
    with open('evaluaciones.json', 'r', encoding='utf-8') as f:
        evals = json.load(f)

    if not database.supabase:
        print("No hay conexión a Supabase, no hay nada que sincronizar remotamente.")
        return

    try:
        response = database.supabase.table('user_data').select('user_id').execute()
        users = response.data
        for u in users:
            uid = u['user_id']
            print(f"Sincronizando usuario: {uid}")
            
            # Tenemos que usar un update directo
            evals_str = json.dumps(evals, ensure_ascii=False)
            database.supabase.table('user_data').update({'evaluaciones': evals_str}).eq('user_id', uid).execute()
            
        print(f"Exito. Sincronizados {len(users)} usuarios en Supabase.")
    except Exception as e:
        print(f"Error en la sincronización: {e}")

if __name__ == '__main__':
    sync_all()
