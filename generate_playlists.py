import requests
import os

def gerar_m3u():
    print("Iniciando busca na API da Pluto TV...")
    
    # Cria a pasta 'playlists' se ela não existir
    os.makedirs("playlists", exist_ok=True)
    
    url_api = "https://api.pluto.tv/v2/channels"
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/133.0.0.0"}
    
    try:
        resposta = requests.get(url_api, headers=headers)
        canais = resposta.json()
        
        linhas_m3u = ["#EXTM3U"]
        
        for canal in canais:
            nome = canal.get("name", "Desconhecido")
            
            # Tenta pegar a logo do canal (cor ou sólida)
            logo = canal.get("colorLogoPNG", "")
            if not logo:
                logo = canal.get("solidColorLogoPNG", "")
            
            # Pega a categoria (ex: Filmes, Séries)
            categoria = "Outros"
            if "category" in canal and canal["category"]:
                categoria = canal["category"].get("name", "Outros")
            
            id_canal = canal.get("_id", "")
            if id_canal:
                # Link oficial de streaming da Pluto TV
                url_stream = f"https://service-stitcher.clusters.pluto.tv/v1/stitch/embed/hls/channel/{id_canal}/master.m3u8"
                
                # Adiciona as informações no arquivo no formato M3U
                linhas_m3u.append(f'#EXTINF:-1 tvg-logo="{logo}" group-title="{categoria}",{nome}')
                linhas_m3u.append(url_stream)
        
        # Salva o arquivo final na pasta playlists
        caminho_arquivo = "playlists/pluto_br.m3u"
        with open(caminho_arquivo, "w", encoding="utf-8") as f:
            f.write("\n".join(linhas_m3u))
            
        print(f"Sucesso! Playlist gerada com {len(canais)} canais.")
        
    except Exception as e:
        print(f"Erro ao gerar playlist: {e}")

if __name__ == "__main__":
    gerar_m3u()
