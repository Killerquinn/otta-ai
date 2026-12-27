import httpx

from .models import Style
from .exceptions import RewriteError

OLLAMA_URL = 'http://localhost:11434/api/chat'
BASE_PROMPT = 'Return only the rewritten text, without any explanations, in the original language.'

def rewrite_text(text:str, style: Style) -> str:
    
    try:
        response = httpx.post(
            OLLAMA_URL,
            json={
                'model': 'gemma3:4b',
                'stream': False,
                'options': {'temperature':0.3},
                'messages': [
                    {'role': 'system', 'content':f'{BASE_PROMPT}\n\n{style.prompt}'},
                    {'role': 'user', 'content': text},
                ],
            },
            timeout=120,
        )
        response.raise_for_status()
        data = response.json()
    except httpx.HTTPError as e:
        raise RewriteError() from e


    result = data['message']['content'].strip()
    
    if not result:
        raise RewriteError('empty response')

    return result 