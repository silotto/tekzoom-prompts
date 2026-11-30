# MesaLivre — prompts na ordem de uso

Tablet Android com caneta virando mesa digitalizadora para PC Windows. Grátis e open source.

O `AGENTS.md` deste projeto está [neste mesmo diretório](./AGENTS.md). Crie ele antes de começar: rode `/init` e depois substitua o conteúdo gerado por ele.

> Atenção de ambiente: o servidor precisa rodar no Windows nativo, nunca no WSL. A injeção de caneta usa a `user32.dll`, que o WSL não alcança, e o WSL ainda fica atrás de NAT, então o tablet não enxerga o servidor.

---

## 1. Modo plan — desenhar o caminho antes de escrever código

Tecle Tab para entrar no modo plan.

```text
Leia o AGENTS.md. Monte um plano em etapas para a primeira versão do MesaLivre, nesta ordem: 1) injeção de caneta no Windows com um script de teste, 2) servidor com WebSocket, 3) página do tablet, 4) PIN e QR code, 5) config.json com área do monitor e atalhos. Não escreva código ainda. Aponte os riscos e como vamos testá-los.
```

---

## 2. Build — só a etapa 1, a parte que pode não funcionar

```text
Faça só a etapa 1 do plano: server/pen_windows.py e scripts/testar_caneta.py. O script deve desenhar uma linha na tela com pressão crescente. Não faça mais nada além disso.
```

A ideia é validar a injeção de caneta sozinha, sem tablet nenhum. Se isso não funcionar, nada do resto importa.

---

## 3. Build — servidor, página, PIN e QR code

```text
Agora as etapas 2, 3 e 4: servidor com WebSocket, a página web para o tablet, o PIN de 4 dígitos e o QR code no terminal. Crie o iniciar.bat e o requirements.txt. Quando terminar, me diga o comando para rodar e como testar no tablet.
```

---

## 4. Ajuste — quando o traço sai ruim no Krita

Troque o que está entre colchetes pelo defeito que você viu.

```text
No Krita o traço está [descreva: serrilhado, atrasado, sem pressão]. Investigue a causa no servidor e na página, proponha a correção e aplique. Depois me diga como medir se melhorou.
```

---

## 5. Área do monitor e botões de atalho

```text
Implemente a escolha da área do monitor (monitor inteiro, monitor específico ou retângulo) e os botões de atalho na página, tudo lido do config.json. Mantenha a proporção por padrão. Mostre um exemplo de config.json com 4 atalhos.
```

---

## 6. Comando personalizado do OpenCode

Salve como `.opencode/command/testar.md`:

```markdown
---
description: Roda o teste da caneta e relata o resultado
---
Rode scripts/testar_caneta.py, diga se a injeção funcionou e liste qualquer erro.
```

Depois é só chamar `/testar` dentro do OpenCode.

---

## 7. README e revisão final

```text
Escreva o README.md em português com instalação em 3 passos, um trecho explicando o modo USB com adb reverse e a licença MIT. Revise tudo e liste o que ainda não foi testado.
```

---

## Conectando pelo cabo USB

Com a depuração USB ligada no tablet e o `adb` instalado no Windows:

```bash
adb devices
adb reverse tcp:8765 tcp:8765
```

No tablet, abra `http://localhost:8765`. Troque `8765` pela porta que o servidor mostrou no terminal — se os dois números não baterem, não abre nada.

Para conferir o que já existe e limpar uma ponte antiga:

```bash
adb reverse --list
adb reverse --remove tcp:8765
```
