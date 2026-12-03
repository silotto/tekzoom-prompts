# 5 Skills Open Source Para Turbinar Seu Agente de IA

Fala, Tekers! Essas são as 5 skills open source do vídeo de 03/12/2026 do canal TekZoom. Todas são gratuitas e funcionam com vários agentes, como OpenCode e Claude Code.

| Skill | O que faz |
| --- | --- |
| [Superpowers](https://github.com/obra/superpowers) | Faz o agente pensar, planejar, testar e revisar antes de sair codando |
| [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | Guia de design: design system, paletas, tipografia e boas práticas por stack |
| [Impeccable](https://github.com/pbakaus/impeccable) | Comandos de design (polish, critique, audit) e um detector de interface com "cara de IA" |
| [Planning with Files](https://github.com/OthmanAdi/planning-with-files) | Guarda o plano em arquivos para o agente não se perder, nem depois de um `/clear` |
| [Caveman](https://github.com/JuliusBrussee/caveman) | Respostas curtas "de homem das cavernas" para gastar menos tokens |

## Como instalar

Os comandos abaixo foram tirados do README de cada projeto em 03/12/2026. Se algo mudar, o repositório oficial sempre tem a versão mais recente.

### 1. Superpowers

No Claude Code:

```
/plugin install superpowers@claude-plugins-official
```

Para OpenCode e outros agentes, siga a seção de instalação do repositório: cada agente tem o seu passo a passo.

### 2. UI UX Pro Max

```
npm install -g ui-ux-pro-max-cli
uipro init --ai <seu-agente>
```

No Claude Code também dá para instalar pelo marketplace:

```
/plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill
/plugin install ui-ux-pro-max@ui-ux-pro-max-skill
```

### 3. Impeccable

Na raiz do seu projeto:

```
npx impeccable install
```

Depois, reabra o agente e rode `/impeccable init`.

### 4. Planning with Files

```
npx skills add OthmanAdi/planning-with-files --skill planning-with-files -g
```

### 5. Caveman

```
npx skills add JuliusBrussee/caveman -g
```

## Curso grátis de OpenCode

Quer ir além? A playlist completa está aqui: https://youtube.com/playlist?list=PLRf81z22Wzq8

Bons estudos e bora construir!
