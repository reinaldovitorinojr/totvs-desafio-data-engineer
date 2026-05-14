from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.models.param import Param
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

def etl_process(**kwargs):
    """
    kwargs['dag_run'].conf captura os parâmetros passados no trigger.
    kwargs['params'] captura o valor padrão caso nada seja passado.
    """
    # Busca o nome do pokemon enviado no trigger, ou usa o padrão do params
    pokemon_name = kwargs['dag_run'].conf.get('pokemon_name') or kwargs['params']['pokemon_name']
    
    print(f"Iniciando extração parametrizada para: {pokemon_name}")
    
    raw_data = fetch_pokemon_data(pokemon_name)
    if not raw_data:
        raise ValueError(f"Pokémon {pokemon_name} não encontrado!")

    clean_data = transform_data(raw_data)
    load_all_data(clean_data)
    
    print(f"Processo de {pokemon_name} finalizado com sucesso!")

with DAG(
    'dag_etl_poke_eventual',
    default_args=default_args,
    description='Pipeline ETL disparado via parâmetro manual',
    schedule_interval=None, # Definimos como None pois é uma DAG de disparo manual
    catchup=False,
    # Define o formulário que aparecerá na interface do Airflow
    params={
        "pokemon_name": Param("pikachu", type="string", description="Nome do Pokémon para processar")
    },
) as dag:

    task_run_etl = PythonOperator(
        task_id='run_pokemon_etl_manual',
        python_callable=etl_process,
    )

    task_run_etl