# BrainFocus 🎧

Um script leve, focado e 100% nativo em Python para tocar som ambiente (binaural) no fundo enquanto você trabalha ou estuda. 
Ele baixa o áudio automaticamente na primeira vez, corta para 30 minutos (para economizar espaço) e o reproduz em loop infinito nativamente pelo Windows.

## Demonstração

| Estado: Tocando | Estado: Pausado |
| :---: | :---: |
| ![BrainFocus CLI - Tocando](assets/playing.png) | ![BrainFocus CLI - Pausado](assets/paused.png) |

## Pré-requisitos

1. **Python 3** (Obrigatório)
2. **FFmpeg** (Obrigatório, para o download e extração do áudio)
3. Instalar o `yt-dlp` via pip:
   ```powershell
   pip install yt-dlp
   ```

## Como configurar e executar de qualquer lugar (Variáveis de Ambiente / PATH)

O script **não é adicionado ao PATH automaticamente**. Para que você consiga digitar `brainfocus` em qualquer terminal e o programa rodar, você precisa adicionar a pasta deste projeto ao seu `PATH` do Windows.

### Passo a passo para adicionar ao PATH manualmente:
1. Abra o Menu Iniciar, pesquise por **"Variáveis de Ambiente"** e clique em **Editar as variáveis de ambiente de sistema**.
2. Clique no botão **Variáveis de Ambiente...** (na parte inferior).
3. Na seção "Variáveis de usuário", encontre a variável **Path** e clique em **Editar**.
4. Clique em **Novo** e cole o caminho completo desta pasta. Exemplo:
   `C:\caminho\para\BrainFocus`
5. Clique em **OK** em todas as janelas para salvar.
6. **Feche o seu terminal atual e abra um novo.**

*(Se preferir via linha de comando no PowerShell, execute dentro da pasta do projeto):*
```powershell
$caminho = "C:\caminho\para\BrainFocus"
$pathAtual = [Environment]::GetEnvironmentVariable('PATH', 'User')
if ($pathAtual -notmatch [regex]::Escape($caminho)) {
    [Environment]::SetEnvironmentVariable('PATH', $pathAtual + ";" + $caminho, 'User')
    Write-Host "Adicionado ao PATH com sucesso!"
}
```

## Como Usar

Com o PATH configurado e o terminal reiniciado, basta digitar:
```powershell
brainfocus
```

### Controles
- **[ENTER]**: Alterna entre **Tocar** (Play) e **Pausar** (Pause).
- **[CTRL+C]**: Encerra o script com segurança.
- **Volume**: Como o áudio usa o subsistema nativo do Windows, você pode alterar o volume procurando pelo aplicativo "Python" no **Mixer de Volume do Windows**.

## Como funciona?
- O arquivo `brainfocus.bat` serve como um atalho que redireciona o comando para o `brainfocus.py`.
- Na primeira execução, o `yt-dlp` baixará o som do YouTube e o `ffmpeg` o cortará para exatos 30 minutos (salvando como `.wav`).
- O script então usa a biblioteca `winsound` nativa do Windows, rodando o som de forma assíncrona (`SND_ASYNC`) e repetindo automaticamente (`SND_LOOP`).
- A interface de terminal será atualizada visualmente com ASCII Art sempre que houver mudança de estado.
