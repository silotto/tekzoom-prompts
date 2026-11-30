# MesaLivre

Transforma um tablet Android com caneta em uma mesa digitalizadora para um PC Windows. Grátis, open source (licença MIT), sem conta e sem nuvem.

## Arquitetura
- server/: Python 3.11 ou superior, rodando no Windows nativo e nunca no WSL, porque a injeção de caneta usa a user32.dll e o WSL fica atrás de NAT. Um único processo com servidor HTTP e WebSocket (biblioteca aiohttp). Serve a pasta web/.
- web/: uma página só (HTML, CSS e JavaScript puro, sem framework e sem build), aberta no Chrome do tablet.
- server/pen_windows.py: injeta a caneta no Windows com ctypes, usando CreateSyntheticPointerDevice e InjectSyntheticPointerInput (tipo caneta). Nenhuma dependência nativa.
- config.json: área do monitor, atalhos e opções. O usuário edita sem mexer no código.

## Regras de segurança
- Tudo roda só na rede local. Sem login, sem telemetria, sem chamadas para a internet.
- O servidor mostra um PIN de 4 dígitos no terminal. A página só controla a caneta depois de digitar o PIN. Ninguém na mesma rede pode assumir o controle sem ele.
- O terminal mostra o endereço http://IP:PORTA e um QR code para abrir no tablet.

## Regras da caneta
- Só eventos com pointerType igual a pen controlam o cursor. Toque de dedo e palma são ignorados (rejeição de palma). Existe uma opção para aceitar dedo, desligada por padrão.
- A página envia posição normalizada de 0 a 1, pressão de 0 a 1, tiltX, tiltY e os botões. Usar getCoalescedEvents para o traço ficar suave.
- Passar o cursor sem encostar (hover) move o cursor sem desenhar.
- O servidor converte para as coordenadas do monitor escolhido.
- A área do monitor pode ser: monitor inteiro, um monitor específico ou um retângulo. O padrão mantém a proporção da área do tablet.

## Atalhos
- A página mostra botões de atalho (por exemplo Ctrl+Z, B, E) definidos em config.json. O servidor envia as teclas ao Windows.

## USB (opcional)
- Documentar no README: com a depuração USB ligada e o adb instalado, rodar adb reverse tcp:PORTA tcp:PORTA e abrir http://localhost:PORTA no tablet.

## Arquivos obrigatórios
- README.md em português, com instalação em 3 passos.
- LICENSE (MIT), requirements.txt e iniciar.bat (duplo clique para rodar).
- scripts/testar_caneta.py: injeta uma linha com pressão crescente, para validar a injeção sem o tablet.

## Como trabalhar
- Código simples, com comentários em português e funções curtas. Dependências só aiohttp e qrcode.
- Nunca copiar código, nome, logo ou imagens do VirtualTablet nem de outro app.
- Mudança grande: usar o modo plan antes. Depois de mudar, rodar e explicar como testar.
- Não dizer que algo funciona sem ter rodado.
