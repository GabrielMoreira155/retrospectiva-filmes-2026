"""Gera story/story-1.jpg, 2 e 3 a partir de fonte/story.html. Precisa de Chrome e Pillow."""
import pathlib, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image

raiz = pathlib.Path(__file__).resolve().parent.parent
chrome = next(p for p in (
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
) if pathlib.Path(p).exists())

def gerar(n):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        png = pathlib.Path(t) / "s.png"
        subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
            f"--user-data-dir={t}/perfil", "--window-size=1080,2100", "--virtual-time-budget=8000",
            f"--screenshot={png}", f"{(raiz / 'fonte/story.html').as_uri()}#{n}"],
            check=True, timeout=50, capture_output=True)
        with Image.open(png) as im:
            im.convert("RGB").crop((0, 0, 1080, 1920)).save(raiz / f"story/story-{n}.jpg", quality=90)

with ThreadPoolExecutor(3) as ex:
    list(ex.map(gerar, (1, 2, 3)))
