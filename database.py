import os
import json
from dotenv import load_dotenv
from supabase import create_client, Client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

if SUPABASE_URL and SUPABASE_KEY:
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
else:
    print("ADVERTENCIA: No se encontraron SUPABASE_URL o SUPABASE_KEY en .env")
    supabase = None

ARCHIVO_JSON = "evaluaciones.json"
ARCHIVO_CODIGO = "codigo_guardado.json"

def get_default_evaluaciones():
    if os.path.exists(ARCHIVO_JSON):
        with open(ARCHIVO_JSON, "r", encoding="utf-8") as f:
            return f.read()
    return "[]"

def get_default_codigo():
    if os.path.exists(ARCHIVO_CODIGO):
        with open(ARCHIVO_CODIGO, "r", encoding="utf-8") as f:
            return f.read()
    return "{}"

def normalizar_esquema_evaluaciones(evals):
    if not isinstance(evals, list):
        return evals
    for idx, e in enumerate(evals):
        if "id" not in e:
            e["id"] = idx + 1
        if "preguntas" in e and isinstance(e["preguntas"], list):
            for p in e["preguntas"]:
                if "soporte" not in p or p["soporte"] is None:
                    p["soporte"] = []
                if "nombre_archivo" not in p or p["nombre_archivo"] is None or p["nombre_archivo"].strip() == "":
                    p["nombre_archivo"] = "main.py"
    return evals

def leer_evaluaciones(user_id="default"):
    if not supabase:
        try:
            default_evals = get_default_evaluaciones()
            evals = json.loads(default_evals)
            return normalizar_esquema_evaluaciones(evals)
        except Exception as e:
            print(f"Error leyendo evaluaciones locales: {e}")
            return []
    
    try:
        response = supabase.table('user_data').select('evaluaciones').eq('user_id', user_id).execute()
        
        if response.data and len(response.data) > 0 and response.data[0].get('evaluaciones'):
            evals_str = response.data[0]['evaluaciones']
            try:
                evals = json.loads(evals_str)
                return normalizar_esquema_evaluaciones(evals)
            except Exception:
                return json.loads(evals_str)
    except Exception as e:
        print(f"Error leyendo de Supabase: {e}")

    # Si no existe en la BD o falla
    default_evals = get_default_evaluaciones()
    default_codigo = get_default_codigo()
    
    try:
        normalized_default = normalizar_esquema_evaluaciones(json.loads(default_evals))
        default_evals_str = json.dumps(normalized_default, ensure_ascii=False)
    except Exception:
        default_evals_str = default_evals

    try:
        supabase.table('user_data').insert({
            'user_id': user_id,
            'evaluaciones': default_evals_str,
            'codigo_guardado': default_codigo
        }).execute()
    except Exception as e:
        print(f"Error insertando default en Supabase: {e}")
        
    return json.loads(default_evals_str)

def guardar_evaluaciones(datos, user_id="default", user_email=""):
    datos_normalizados = normalizar_esquema_evaluaciones(datos)
    
    if not supabase:
        # Fallback local para desarrollo si es el usuario default o administrador local
        if user_id == "default" or user_email == "benjaquijada57@gmail.com":
            try:
                with open(ARCHIVO_JSON, "w", encoding="utf-8") as f:
                    json.dump(datos_normalizados, f, indent=4, ensure_ascii=False)
            except Exception as e:
                print(f"Error guardando evaluaciones localmente: {e}")
        return
        
    evals_str = json.dumps(datos_normalizados, ensure_ascii=False)
    
    try:
        response = supabase.table('user_data').select('user_id').eq('user_id', user_id).execute()
        if not response.data or len(response.data) == 0:
            default_codigo = get_default_codigo()
            supabase.table('user_data').insert({
                'user_id': user_id,
                'evaluaciones': evals_str,
                'codigo_guardado': default_codigo
            }).execute()
        else:
            supabase.table('user_data').update({
                'evaluaciones': evals_str
            }).eq('user_id', user_id).execute()
    except Exception as e:
        print(f"Error guardando evaluaciones en Supabase: {e}")
    
    if user_email == "benjaquijada57@gmail.com":
        with open(ARCHIVO_JSON, "w", encoding="utf-8") as f:
            json.dump(datos_normalizados, f, indent=4, ensure_ascii=False)

def leer_codigo_guardado(user_id="default"):
    if not supabase:
        try:
            default_codigo = get_default_codigo()
            return json.loads(default_codigo)
        except Exception:
            return {}
        
    try:
        response = supabase.table('user_data').select('codigo_guardado').eq('user_id', user_id).execute()
        if response.data and len(response.data) > 0 and response.data[0].get('codigo_guardado'):
            codigo_str = response.data[0]['codigo_guardado']
            return json.loads(codigo_str)
    except Exception as e:
        print(f"Error leyendo código de Supabase: {e}")
        
    default_codigo = get_default_codigo()
    return json.loads(default_codigo)

def escribir_codigo_guardado(datos, user_id="default"):
    if not supabase:
        try:
            with open(ARCHIVO_CODIGO, "w", encoding="utf-8") as f:
                json.dump(datos, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"Error guardando código localmente: {e}")
        return
        
    codigo_str = json.dumps(datos, ensure_ascii=False)
    try:
        response = supabase.table('user_data').select('user_id').eq('user_id', user_id).execute()
        if not response.data or len(response.data) == 0:
            default_evals = get_default_evaluaciones()
            try:
                normalized_default = normalizar_esquema_evaluaciones(json.loads(default_evals))
                default_evals_str = json.dumps(normalized_default, ensure_ascii=False)
            except Exception:
                default_evals_str = default_evals
                
            supabase.table('user_data').insert({
                'user_id': user_id,
                'evaluaciones': default_evals_str,
                'codigo_guardado': codigo_str
            }).execute()
        else:
            supabase.table('user_data').update({
                'codigo_guardado': codigo_str
            }).eq('user_id', user_id).execute()
    except Exception as e:
        print(f"Error guardando código en Supabase: {e}")
