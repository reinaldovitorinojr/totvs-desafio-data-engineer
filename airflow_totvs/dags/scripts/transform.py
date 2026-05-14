def extract_id_from_url(url):
    return int(url.strip('/').split('/')[-1])

def transform_data(raw_data):
    # Organiza os dados em um dicionário estruturado para o banco
    processed = {
        "pokemon": {
            "id": raw_data['id'],
            "name": raw_data['name'],
            "base_experience": raw_data['base_experience']
        },
        "stats": [
            {
                "id": extract_id_from_url(s['stat']['url']),
                "name": s['stat']['name'],
                "base_stat": s['base_stat'],
                "effort": s['effort']
            } for s in raw_data['stats']
        ],
        "types": [
            {
                "id": extract_id_from_url(t['type']['url']),
                "name": t['type']['name'],
                "slot": t['slot']
            } for t in raw_data['types']
        ],
        "abilities": [
            {
                "id": extract_id_from_url(a['ability']['url']),
                "name": a['ability']['name'],
                "is_hidden": a['is_hidden'],
                "slot": a['slot']
            } for a in raw_data['abilities']
        ],
        "versions": [
            {
                "id": extract_id_from_url(v['version']['url']),
                "name": v['version']['name'],
                "game_index": v['game_index']
            } for v in raw_data['game_indices']
        ]
    }
    return processed