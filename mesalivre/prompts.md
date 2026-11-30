# MesaLivre — tablet virando mesa digitalizadora

Transforma um tablet Android com caneta em mesa digitalizadora para um PC Windows. Grátis, open source, sem conta e sem nuvem. Funciona com Krita, Photoshop, Blender ou qualquer programa que aceite caneta.

O `AGENTS.md` está [aqui](./AGENTS.md).

---

## Antes de começar, uma coisa de ambiente

O servidor precisa rodar no **Windows nativo**, nunca dentro do WSL.

São dois motivos, e os dois são definitivos. A injeção de caneta usa a `user32.dll`, que o WSL não alcança. E o WSL fica atrás de NAT, então o tablet não consegue enxergar o servidor na rede.

Se você usa WSL no dia a dia, tudo bem desenvolver lá, mas o projeto tem que ficar num caminho do Windows (`/mnt/c/...`) e ser executado pelo Python do Windows (`py`).

Você vai precisar de: Python no Windows, um tablet Android com caneta, e um programa de desenho para testar.

---

## 1. Modo plan — desenhar o caminho antes de escrever código

Rode `/init`, substitua pelo `AGENTS.md` desta pasta, e tecle Tab para entrar no plan.

```text
Leia o AGENTS.md. Monte um plano em etapas para a primeira versão do MesaLivre, nesta ordem: 1) injeção de caneta no Windows com um script de teste, 2) servidor com WebSocket, 3) página do tablet, 4) PIN e QR code, 5) config.json com área do monitor e atalhos. Não escreva código ainda. Aponte os riscos e como vamos testá-los.
```

---

## 2. Build — só a etapa 1, que é a que pode não funcionar

```text
Faça só a etapa 1 do plano: server/pen_windows.py e scripts/testar_caneta.py. O script deve desenhar uma linha na tela com pressão crescente. Não faça mais nada além disso.
```

**Essa é a ideia mais aproveitável deste projeto inteiro.** A injeção de caneta no Windows é a parte que pode simplesmente não funcionar na sua máquina. Então ela vem primeiro, sozinha, com um script que testa ela sem tablet nenhum.

Se aquilo falhar, você descobriu em cinco minutos em vez de depois de construir servidor, página e interface. Vale para qualquer projeto: a parte incerta vai para o começo.

---

## 3. Build — servidor, página, PIN e QR code

```text
Agora as etapas 2, 3 e 4: servidor com WebSocket, a página web para o tablet, o PIN de 4 dígitos e o QR code no terminal. Crie o iniciar.bat e o requirements.txt. Quando terminar, me diga o comando para rodar e como testar no tablet.
```

O PIN existe porque o servidor fica aberto na rede local. Sem ele, qualquer um no mesmo Wi-Fi controla o seu cursor.

---

## 4. Ajuste — quando o traço sai ruim

Troque o que está entre colchetes pelo defeito que você está vendo:

```text
No Krita o traço está [descreva: serrilhado, atrasado, sem pressão]. Investigue a causa no servidor e na página, proponha a correção e aplique. Depois me diga como medir se melhorou.
```

Traço serrilhado costuma ser falta de `getCoalescedEvents`. Traço atrasado é latência de rede, e é aí que o cabo USB ajuda. Traço sem pressão geralmente é a caneta do tablet não reportando pressão no navegador.

---

## 5. Área do monitor e botões de atalho

```text
Implemente a escolha da área do monitor (monitor inteiro, monitor específico ou retângulo) e os botões de atalho na página, tudo lido do config.json. Mantenha a proporção por padrão. Mostre um exemplo de config.json com 4 atalhos.
```

Manter a proporção importa mais do que parece: tablet e monitor têm formatos diferentes, e sem isso o seu círculo sai oval.

---

## 6. Comando personalizado

Salve como `.opencode/command/testar.md`:

```markdown
---
description: Roda o teste da caneta e relata o resultado
---
Rode scripts/testar_caneta.py, diga se a injeção funcionou e liste qualquer erro.
```

Depois é só `/testar`.

---

## 7. README e revisão final

```text
Escreva o README.md em português com instalação em 3 passos, um trecho explicando o modo USB com adb reverse e a licença MIT. Revise tudo e liste o que ainda não foi testado.
```

Esse "liste o que ainda não foi testado" no fim é um bom hábito. A IA tende a dizer que está tudo pronto; pedir a lista do que ela não verificou traz a resposta mais honesta.

---

## Conectando pelo cabo USB

Pelo Wi-Fi funciona, mas o cabo tira a latência e é o que vale a pena se você for desenhar de verdade.

Com a depuração USB ligada no tablet e o `adb` instalado no Windows:

```bash
adb devices
adb reverse tcp:8765 tcp:8765
```

No tablet, abra `http://localhost:8765`.

**Troque `8765` pela porta que o servidor mostrou no terminal.** Esse é o erro mais comum: o servidor sobe numa porta e o `adb reverse` aponta para outra, e aí não abre nada no tablet, sem mensagem de erro nenhuma.

Para ver o que já existe e limpar uma ponte antiga:

```bash
adb reverse --list
adb reverse --remove tcp:8765
```

Se o `adb devices` não listar nada, o problema é anterior: depuração USB desligada, cabo só de carga, ou a autorização do computador não aceita no tablet.

---

## Limites que valem saber antes

A injeção de caneta depende do Windows 10 versão 1809 ou mais novo. Programas que exigem driver de tablet certificado (alguns recursos do Photoshop, por exemplo) podem não reconhecer a caneta sintética. Krita, Blender e a maioria dos programas de desenho aceitam sem problema.
