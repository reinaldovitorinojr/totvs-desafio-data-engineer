from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.models import Variable
from datetime import datetime, timedelta

# Importando as funções dos seus arquivos
from scripts.extract import fetch_pokemon_data
from scripts.transform import transform_data
from scripts.load import load_all_data

default_args = {
    'owner': 'reinaldo',
    'depends_on_past': False,
    'start_date': datetime(2026, 5, 11),
    'email_on_failure': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=5),
}

def etl_process(pokemon_name):
    print(f"Iniciando extração para: {pokemon_name}")
    raw_data = fetch_pokemon_data(pokemon_name)
    if not raw_data:
        raise ValueError(f"Pokémon {pokemon_name} não encontrado!")

    print(f"Transformando dados de {pokemon_name}...")
    clean_data = transform_data(raw_data)

    print(f"Carregando {pokemon_name} no PostgreSQL...")
    load_all_data(clean_data)
    print(f"Processo de {pokemon_name} finalizado com sucesso!")

with DAG(
    'dag_etl_poke_lista',
    default_args=default_args,
    description='Pipeline ETL para capturar lista de pokemons das Variables',
    schedule_interval='@daily',
    catchup=False
) as dag:

    # 1. Recupera a lista da variável criada na UI. 
    # deserialize_json=True transforma a string JSON de volta em uma lista Python
    pokemons = Variable.get("lista_pokemons", deserialize_json=True, default_var=["pikachu"])

    # 2. Cria uma tarefa dinâmica para cada pokemon da lista
    for pokemon in pokemons:
        task_run_etl = PythonOperator(
            task_id=f'run_etl_{pokemon}', # O ID da task deve ser único
            python_callable=etl_process,
            op_kwargs={'pokemon_name': pokemon},
        )
        
        task_run_etl # Como as tasks são independentes, não precisamos de >> entre elas