------------------------
-- FUNCAO UPDATE
------------------------
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

------------------------
-- POKEMON
------------------------
CREATE TABLE IF NOT EXISTS pokemon (
    id INT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    base_experience INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE OR REPLACE TRIGGER update_pokemon_modtime
    BEFORE UPDATE ON pokemon
    FOR EACH ROW EXECUTE PROCEDURE update_updated_at_column();

------------------------
-- TYPES
------------------------
CREATE TABLE IF NOT EXISTS types (
    id INT PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE OR REPLACE TRIGGER update_types_modtime
    BEFORE UPDATE ON types
    FOR EACH ROW EXECUTE PROCEDURE update_updated_at_column();

------------------------
-- POKEMON_TYPE (Relacionamento)
------------------------
CREATE TABLE IF NOT EXISTS pokemon_type (
    pokemon_id INT REFERENCES pokemon(id),
    type_id INT REFERENCES types(id), -- Agora aponta corretamente para 'type'
    slot INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (pokemon_id, type_id)
);

CREATE OR REPLACE TRIGGER update_pokemon_type_modtime
    BEFORE UPDATE ON pokemon_type
    FOR EACH ROW EXECUTE PROCEDURE update_updated_at_column();

------------------------
-- STAT
------------------------
CREATE TABLE IF NOT EXISTS stat (
    id INT PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE OR REPLACE TRIGGER update_stat_modtime
    BEFORE UPDATE ON stat
    FOR EACH ROW EXECUTE PROCEDURE update_updated_at_column();

------------------------
-- POKEMON STAT
------------------------
CREATE TABLE IF NOT EXISTS pokemon_stat (
    pokemon_id INT REFERENCES pokemon(id),
    stat_id INT REFERENCES stat(id), -- Agora aponta corretamente para 'type'
    base_stat INT,
    effort INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (pokemon_id, stat_id)
);

CREATE OR REPLACE TRIGGER update_pokemon_stat_modtime
    BEFORE UPDATE ON pokemon_stat
    FOR EACH ROW EXECUTE PROCEDURE update_updated_at_column();

------------------------
-- ABILITY
------------------------
CREATE TABLE IF NOT EXISTS ability (
    id INT PRIMARY KEY,
    name VARCHAR(100) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE OR REPLACE TRIGGER update_ability_modtime
    BEFORE UPDATE ON ability
    FOR EACH ROW EXECUTE PROCEDURE update_updated_at_column();

------------------------
-- POKEMON ABILITY
------------------------
CREATE TABLE IF NOT EXISTS pokemon_ability (
    pokemon_id INT REFERENCES pokemon(id),
    ability_id INT REFERENCES ability(id),
    is_hidden BOOLEAN,
    slot INT,
    PRIMARY KEY (pokemon_id, ability_id)
);

CREATE OR REPLACE TRIGGER update_pokemon_ability_modtime
    BEFORE UPDATE ON pokemon_ability
    FOR EACH ROW EXECUTE PROCEDURE update_updated_at_column();

------------------------
-- VERSIONS
------------------------
CREATE TABLE IF NOT EXISTS versions (
    id INT PRIMARY KEY,
    name VARCHAR(100) UNIQUE NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE OR REPLACE TRIGGER update_versions_modtime
    BEFORE UPDATE ON versions
    FOR EACH ROW EXECUTE PROCEDURE update_updated_at_column();

------------------------
-- POKEMON VERSION
------------------------
CREATE TABLE IF NOT EXISTS pokemon_version (
    pokemon_id INT REFERENCES pokemon(id),
    version_id INT REFERENCES versions(id),
    game_index INT,
    PRIMARY KEY (pokemon_id, version_id)
);

CREATE OR REPLACE TRIGGER update_pokemon_version_modtime
    BEFORE UPDATE ON pokemon_version
    FOR EACH ROW EXECUTE PROCEDURE update_updated_at_column();