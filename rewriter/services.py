import httpx

from .models import Style

OLLAMA_URL = 'http://localhost:11434/api/chat'
BASE_PROMPT = 'Return only the rewritten text, without any explanations, in the original language.'

def rewrite_text(text:str, style: Style) -> str:
    
    response = httpx.post(
        OLLAMA_URL,
        json={
            'model': 'gemma3:4b',
            'stream': False,
            'messages': [
                {'role': 'system', 'content':f'{BASE_PROMPT}\n\n{style.prompt}'},
                {'role': 'user', 'content': text},
                {'options': {'temperature':0.3}}
            ],
        },
        timeout=120,
    )
    response.raise_for_status()
    data = response.json()

    return data['message']['content'].strip()