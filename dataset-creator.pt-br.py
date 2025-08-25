# Instale a biblioteca para fazer scraping de imagens da internet (DuckDuckGo Search)
# pip install -q ddgs requests Pillow

# IMPORTANTE:
# 1. Execute este código em um ambiente local, pois o Google Colab pode ter restrições de rede que impedem o download de imagens.
# 2. Após baixar as imagens, você pode fazer uma limpeza manual para remover imagens irrelevantes ou de baixa qualidade.

from ddgs import DDGS # Biblioteca para buscar imagens no DuckDuckGo
import os
import requests
from PIL import Image
import numpy as np
import shutil

# Passo 1: Define uma função para baixar imagens do DDGS (DuckDuckGo Search)
def download_images(search_term, dest_folder, max_images=200):
    """Baixa imagens para um determinado termo de busca e as salva em uma pasta de destino."""
    print(f"Buscando por '{search_term}' e baixando para '{dest_folder}'...")
    os.makedirs(dest_folder, exist_ok=True)
    
    with DDGS() as ddgs:
        results_generator = ddgs.images(
            query=search_term,
            max_results=max_images,
            region="wt-wt",
            safesearch="off",
            size=None,
            color=None,
            type_image=None,
            layout=None,
            license_image=None
        )

        image_urls = []
        for i, r in enumerate(results_generator):
            if i >= max_images:
                break
            if r and 'image' in r:
                image_urls.append(r['image'])

    downloaded_count = 0
    for i, url in enumerate(image_urls):
        try:
            response = requests.get(url, stream=True, timeout=5)
            response.raise_for_status()
            
            content_type = response.headers.get('content-type')
            if content_type and 'image' in content_type:
                with Image.open(response.raw) as img:
                    img = img.convert("RGB")
                    img.save(f"{dest_folder}/{downloaded_count+1:03d}.jpg", "JPEG")
                    downloaded_count += 1
            else:
                print(f"Skipping URL (não é uma imagem): {url}")

        except Exception as e:
            print(f"Não foi possível baixar {url}. Erro: {e}")

# O restante do código permanece o mesmo...

# Célula 4: Cria a estrutura de diretórios e baixa as imagens
BASE_PATH = 'dataset'
TRAIN_PATH = os.path.join(BASE_PATH, 'train')
VALID_PATH = os.path.join(BASE_PATH, 'validation')

CLASSES = ['watch', 'chair', 'cell_phone', 'beer_can'] # Nomes das classes (altere conforme necessário)
SEARCH_TERMS = { # Termos de busca para cada classe (ajuste conforme necessário)
    'watch': 'wristwatch product photo',
    'chair': 'chair product photo',
    'cell_phone': 'smartphone product photo',
    'beer_can': 'beer can product photo'
}

for cls_name in CLASSES:
    train_cls_path = os.path.join(TRAIN_PATH, cls_name)
    valid_cls_path = os.path.join(VALID_PATH, cls_name)
    os.makedirs(train_cls_path, exist_ok=True)
    os.makedirs(valid_cls_path, exist_ok=True)
    
    download_images(SEARCH_TERMS[cls_name], train_cls_path)

# Célula 5: Divide os dados em conjuntos de treinamento e validação
VALIDATION_SPLIT = 0.2 # 20% para validação

for cls_name in CLASSES:
    train_cls_path = os.path.join(TRAIN_PATH, cls_name)
    valid_cls_path = os.path.join(VALID_PATH, cls_name)
    
    all_files = os.listdir(train_cls_path)
    np.random.seed(42) 
    np.random.shuffle(all_files)
    
    num_to_move = int(len(all_files) * VALIDATION_SPLIT)
    files_to_move = all_files[:num_to_move]
    
    print(f"Movendo {len(files_to_move)} imagens de train/{cls_name} para validation/{cls_name}...")
    for file_name in files_to_move:
        src = os.path.join(train_cls_path, file_name)
        dst = os.path.join(valid_cls_path, file_name)
        shutil.move(src, dst)