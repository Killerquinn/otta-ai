from .models import Style

def rewrite_text(text:str, style: Style) -> str:
    return f'[{style.slug}] {text}'