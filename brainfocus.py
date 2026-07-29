import sys
import os
import winsound
import yt_dlp

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
AUDIO_FILE = os.path.join(BASE_DIR, "brainfocus_audio.wav")
YOUTUBE_URL = "https://www.youtube.com/watch?v=U0eLmyJkQBc"

ASCII_PLAY = """
         TOCANDO

          |\\ 
          | \\ 
          |  \\ 
          |  / 
          | / 
          |/  
"""

ASCII_PAUSE = """
         PAUSADO

          ||  ||
          ||  ||
          ||  ||
          ||  ||
          ||  ||
"""

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def draw_ui(is_paused):
    limpar_tela()
    print("========================================")
    print("        🎧 B R A I N F O C U S          ")
    print("========================================")
    print(" [ENTER]   Pausar / Tocar")
    print(" [CTRL+C]  Sair do programa")
    print("========================================")
    print(" Dica: Altere o volume do 'Python' ")
    print(" no Mixer de Volume do Windows.")
    print("========================================\n")
    
    if is_paused:
        print(ASCII_PAUSE)
    else:
        print(ASCII_PLAY)
    
    print("\n----------------------------------------")
    status = "PAUSADO" if is_paused else "TOCANDO"
    print(f" Estado atual: {status}")
    print("----------------------------------------")
    print("Aguardando comando...", end='', flush=True)

def download_audio():
    limpar_tela()
    print("Baixando o áudio ambiente (Isso acontece apenas na primeira vez, aguarde um momento)...")
    
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': os.path.join(BASE_DIR, "brainfocus_audio"),
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'wav',
        }],
        'postprocessor_args': {
            'ExtractAudio': ['-ss', '00:00:00', '-to', '00:30:00']
        },
        'quiet': True,
        'no_warnings': True
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([YOUTUBE_URL])
    except Exception as e:
        print(f"\nErro ao baixar o áudio: {e}")
        sys.exit(1)

def main():
    if not os.path.exists(AUDIO_FILE):
        download_audio()
    
    # Inicia tocando
    estado_pausa = False
    
    # Desenha a interface inicial
    draw_ui(estado_pausa)

    # Inicia o áudio em loop assincronamente
    winsound.PlaySound(AUDIO_FILE, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP)

    try:
        while True:
            # Fica aguardando o usuário apertar Enter
            sys.stdin.readline()
            
            estado_pausa = not estado_pausa
            
            if estado_pausa:
                # Pausa
                winsound.PlaySound(None, winsound.SND_PURGE)
            else:
                # Retoma
                winsound.PlaySound(AUDIO_FILE, winsound.SND_FILENAME | winsound.SND_ASYNC | winsound.SND_LOOP)
                
            # Atualiza a interface (limpa a tela e redesenha)
            draw_ui(estado_pausa)
            
    except KeyboardInterrupt:
        limpar_tela()
        print("\n\nSaindo do BrainFocus... Até logo!\n")
        winsound.PlaySound(None, winsound.SND_PURGE)
        sys.exit(0)

if __name__ == '__main__':
    main()
