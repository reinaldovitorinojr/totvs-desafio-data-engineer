import os
import psycopg2
from psycopg2 import extras

def get_db_connection():
    """Lê as configurações das variáveis de ambiente e retorna a conexão."""
    try:
        conn = psycopg2.connect(
            dbname=os.getenv('POKEMON_DB_NAME'),
            user=os.getenv('POKEMON_DB_USER'),
            password=os.getenv('POKEMON_DB_PASSWORD'),
            host=os.getenv('POKEMON_DB_HOST'),
            port=os.getenv('POKEMON_DB_PORT')
        )
        return conn
    except Exception as e:
        print(f"Erro ao conectar no banco: {e}")
        raise e

def load_all_data(data):
    """Função principal que orquestra a carga de todas as tabelas."""
    conn = None
    try:
        conn = get_db_connection()
        print('Conectado com sucesso!')
        cur = conn.cursor()

        # Chamada de cada função de carga específica
        # A ordem importa por causa das chaves estrangeiras (FK)
        _load_pokemon_base(cur, data['pokemon'])
        _load_types(cur, data['pokemon']['id'], data['types'])
        _load_stats(cur, data['pokemon']['id'], data['stats'])
        _load_abilities(cur, data['pokemon']['id'], data['abilities'])
        _load_versions(cur, data['pokemon']['id'], data['versions'])

        conn.commit()
        print(f"Carga completa no banco de dados para o Pokémon ID: {data['pokemon']['id']}")
    except Exception as e:
        if conn:
            conn.rollback()
        print(f"Erro crítico no Load: {e}")
        raise e
    finally:
        if conn:
            cur.close()
            conn.close()

def _load_pokemon_base(cur, pokemon_data):
    sql = """
        INSERT INTO pokemon (id, name, base_experience) 
        VALUES (%s, %s, %s) 
        ON CONFLICT (id) DO UPDATE SET 
            name = EXCLUDED.name, 
            base_experience = EXCLUDED.base_experience;
    """
    cur.execute(sql, (pokemon_data['id'], pokemon_data['name'], pokemon_data['base_experience']))

def _load_types(cur, pokemon_id, types_list):
    for t in types_list:
        # Insere na tabela de referência
        cur.execute("INSERT INTO types (id, name) VALUES (%s, %s) ON CONFLICT (id) DO NOTHING", (t['id'], t['name']))
        # Insere no relacionamento
        cur.execute(
            "INSERT INTO pokemon_type (pokemon_id, type_id, slot) VALUES (%s, %s, %s) ON CONFLICT DO NOTHING",
            (pokemon_id, t['id'], t['slot'])
        )

def _load_stats(cur, pokemon_id, stats_list):
    for s in stats_list:
        cur.execute("INSERT INTO stat (id, name) VALUES (%s, %s) ON CONFLICT (id) DO NOTHING", (s['id'], s['name']))
        cur.execute(
            "INSERT INTO pokemon_stat (pokemon_id, stat_id, base_stat, effort) VALUES (%s, %s, %s, %s) ON CONFLICT DO NOTHING",
            (pokemon_id, s['id'], s['base_stat'], s['effort'])
        )

def _load_abilities(cur, pokemon_id, abilities_list):
    for a in abilities_list:
        cur.execute("INSERT INTO ability (id, name) VALUES (%s, %s) ON CONFLICT (id) DO NOTHING", (a['id'], a['name']))
        cur.execute(
            "INSERT INTO pokemon_ability (pokemon_id, ability_id, is_hidden, slot) VALUES (%s, %s, %s, %s) ON CONFLICT DO NOTHING",
            (pokemon_id, a['id'], a['is_hidden'], a['slot'])
        )

def _load_versions(cur, pokemon_id, versions_list):
    for v in versions_list:
        cur.execute("INSERT INTO versions (id, name) VALUES (%s, %s) ON CONFLICT (id) DO NOTHING", (v['id'], v['name']))
        cur.execute(
            "INSERT INTO pokemon_version (pokemon_id, version_id, game_index) VALUES (%s, %s, %s) ON CONFLICT DO NOTHING",
            (pokemon_id, v['id'], v['game_index'])
        )