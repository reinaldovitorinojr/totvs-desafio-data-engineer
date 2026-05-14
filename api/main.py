import os
from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy import create_engine, Column, Integer, String, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session, relationship
from sqlalchemy import ForeignKey
from typing import List, Optional

# 1. Configuração da URL de Conexão (usando suas variáveis de ambiente)
DATABASE_URL = f"postgresql://{os.getenv('POKEMON_DB_USER')}:{os.getenv('POKEMON_DB_PASSWORD')}@{os.getenv('POKEMON_DB_HOST')}:5432/{os.getenv('POKEMON_DB_NAME')}"

# 2. Setup do SQLAlchemy
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# 3. Modelos
class PokemonType(Base):
    __tablename__ = "pokemon_type"
    pokemon_id = Column(Integer, ForeignKey("pokemon.id"), primary_key=True)
    type_id = Column(Integer, ForeignKey("types.id"), primary_key=True)
    slot = Column(Integer)

class Type(Base):
    __tablename__ = "types"
    id = Column(Integer, primary_key=True)
    name = Column(String)

class Pokemon(Base):
    __tablename__ = "pokemon"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    base_experience = Column(Integer)
    
    # Relacionamento para buscar os tipos via tabela associativa
    types = relationship("Type", secondary="pokemon_type")


# 4. Função get_db
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

app = FastAPI(title="Pokemon Data API")


###################################
###         ENDPOINTS           ### 
###################################

# 1. Listagem Geral com Paginação e Filtros
@app.get("/pokemon", tags=["Consulta"], summary="Lista todos os Pokémons")
def list_pokemons(
    skip: int = Query(0, description="Número de registros para pular (offset)"), 
    limit: int = Query(20, description="Quantidade máxima de registros retornados"), 
    min_exp: Optional[int] = Query(None, description="Filtrar por experiência mínima"),
    db: Session = Depends(get_db)
):
    """
    Retorna uma lista paginada de Pokémons. 
    Ideal para alimentar tabelas ou listas no front-end.
    """
    query = db.query(Pokemon)
    if min_exp:
        query = query.filter(Pokemon.base_experience >= min_exp)
    return query.offset(skip).limit(limit).all()

# 2. Busca por Nome (ou ID)
@app.get("/pokemon/{identifier}", tags=["Consulta"], summary="Busca Pokémon por Nome ou ID")
def read_pokemon(identifier: str, db: Session = Depends(get_db)):
    """
    Busca um Pokémon específico no banco de dados.
    - Se o **identificador** for um número, a busca é feita pelo **ID**.
    - Se o **identificador** for texto, a busca é feita pelo **Nome**.
    """
    if identifier.isdigit():
        db_pokemon = db.query(Pokemon).filter(Pokemon.id == int(identifier)).first()
    else:
        db_pokemon = db.query(Pokemon).filter(Pokemon.name == identifier.lower()).first()
        
    if db_pokemon is None:
        raise HTTPException(status_code=404, detail="Pokémon não encontrado")
    return db_pokemon

# 3. Filtro por Tipo (Ex: /pokemon/type/electric)
@app.get("/pokemon/type/{type_name}", tags=["Consulta"], summary="Filtro por tipo")
def get_pokemons_by_type(type_name: str, db: Session = Depends(get_db)):
    """
    O endpoint faz um JOIN (Relacionamento) entre as tabelas Tipo e PokemonTipo.
    Ex: eletric
    """
    pokemons = db.query(Pokemon).join(Pokemon.types).filter(Type.name == type_name.lower()).all()
    return pokemons

# 4. Agregações (Estatísticas)
@app.get("/analytics/stats", tags=["Relatórios"], summary="Estatísticas Gerais")
def get_stats(db: Session = Depends(get_db)):
    """
    Calcula agregações em tempo real sobre todos os Pokémons carregados:
    - Total de registros
    - Média de Experiência Base
    - Pokémon com maior experiência
    """
    stats = db.query(
        func.count(Pokemon.id).label("total"),
        func.avg(Pokemon.base_experience).label("average_exp"),
        func.max(Pokemon.base_experience).label("max_exp")
    ).first()
    
    return {
        "total_count": stats.total,
        "average_experience": round(stats.average_exp, 2) if stats.average_exp else 0,
        "highest_experience": stats.max_exp
    }

# 5. Agregação: Quantidade de Pokémons por Tipo
@app.get("/analytics/types-distribution", tags=["Relatórios"], summary="Quantidade de Pokemons por Tipo")
def get_type_distribution(db: Session = Depends(get_db)):
    results = db.query(
        Type.name, 
        func.count(Pokemon.id).label("count")
    ).join(Pokemon.types).group_by(Type.name).all()
    
    return {row.name: row.count for row in results}