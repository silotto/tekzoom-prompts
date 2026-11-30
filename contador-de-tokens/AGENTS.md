# Projeto: extensão Chrome contador de tokens e custo

- Chrome Extension Manifest V3, JavaScript, HTML e CSS puros, sem frameworks e sem build.
- NÃO usar IA e NÃO fazer chamadas de rede. Tudo roda offline no navegador.
- Interface em português do Brasil, visual limpo com tema escuro.
- Código comentado de forma curta e clara.
- A contagem de tokens é SEMPRE uma estimativa: mostrar a palavra "estimativa" ao lado do número.
- Estimativa: tokens = caracteres / caracteres_por_token (padrão 3.5, editável nas opções).
- Custo em dólar = tokens / 1.000.000 * preço_por_milhão.
- Os modelos ficam em chrome.storage.sync com: nome, preço de entrada por milhão de tokens em USD e janela de contexto em tokens.
- Modelos padrão: Claude Fable 5.2 (8 USD, 1000000), Claude Opus 5.5 (4 USD, 1000000), Claude Sonnet 5.5 (2 USD, 1000000).
- Permissões mínimas: activeTab, scripting e storage.
