# Roteiro de gravação: 9 termos de IA

Vídeo de terça, 08/12. Alvo de 12 minutos.

**Isto não é texto para ler.** É o que precisa ficar de pé em cada cena. Fale do seu jeito. Se você estiver lendo, a animação perde a graça, porque ela já conta metade da história sozinha.

A regra que vale para o vídeo inteiro: **deixe a animação rodar antes de falar.** Entra na cena, conta até dois em silêncio enquanto o primeiro movimento acontece, e só então começa. O espectador precisa ver o que está vendo antes de ouvir o que é.

---

## Antes de apertar o REC

1. Abra o `index.html` com dois cliques.
2. Olhe o canto superior direito. **Se aparecer uma tarja vermelha dizendo que a fonte Anton não carregou**, confira a internet e recarregue. Sem isso o visual sai diferente do padrão do canal.
3. Deixe o navegador em tela cheia (F11 ou Ctrl+Cmd+F). O palco se ajusta sozinho à janela.
4. Teste as teclas: `→` avança, `←` volta, `R` repete a animação da cena, `1` a `9` pula direto para um termo.
5. Comece na capa. Ela não tem número, é só abertura.

**Cada cena anima uma vez e para no estado final.** Nada fica se repetindo atrás de você. Entra na cena, a animação monta o quadro, e aí a tela fica parada o tempo que você quiser para explicar. Quando quiser mostrar o movimento de novo, aperta `R`.

Isso muda o jeito de gravar, para melhor: você pode parar, respirar, voltar atrás numa explicação, e a tela continua exatamente onde estava. Se em algum momento quiser a repetição automática ligada, a tecla `L` liga e desliga.

**A esteira lá em cima mostra cada etapa.** Em todo termo, no alto da tela, uma bolinha rola de estação em estação. Cada estação é uma etapa do termo: ela acende, carimba o número e solta faíscas quando a bolinha chega, no mesmo instante em que a coisa aparece embaixo. Use isso como roteiro de fala: "primeiro isso, aí isso, depois isso". Quando a animação termina, a esteira fica parada com todas as etapas visíveis, e você pode apontar para cada uma enquanto explica.

---

## Gancho: 0:00 a 0:30

Abre já na cena 6, o MCP, com o espaguete de linhas vermelhas na tela. Não explica nada ainda.

O que tem que ficar de pé:

- "Você já ouviu MCP, RAG, embedding, agente. Provavelmente fingiu que entendeu."
- "Eu também fingi, durante um tempo."
- "Hoje eu vou explicar os 9 termos que mais aparecem, cada um com um desenho. Sem slide com definição de dicionário."

Evite prometer duração. Se você falar "em 12 minutos" e o vídeo sair com 16, isso vira comentário.

Aí você vai para a capa (tecla `Home`) e deixa os 9 nomes piscarem.

Fecha o gancho com a promessa concreta: **"No fim, você vai conseguir ler qualquer thread sobre IA sem travar."**

Não prometa que vai ensinar a usar. O vídeo é de vocabulário. Prometer a mais é o que faz o pessoal reclamar nos comentários.

---

## 1. Token · 0:30

**A cena mostra:** a frase se quebrando em pedaços e caindo em caixas numeradas.

O que tem que ficar de pé:
- O modelo não lê letra nem palavra. Lê pedaço.
- Palavra comum vira um pedaço só. Palavra comprida vira vários.
- É por pedaço que você paga, e é por pedaço que ele conta o limite.

O exemplo que vale a pena dar de boca: português gasta mais token que inglês para dizer a mesma coisa. Quem usa API paga mais caro escrevendo em português.

**Não diga** que token é sílaba. Não é, e tem gente que vai no comentário corrigir.

**Não cite contagem exata.** A tela de propósito não traz número nenhum, porque cada modelo tem o seu tokenizador e corta diferente. Se alguém quiser o número do caso dele, tem contador oficial no site de cada provedor. Repare na nota pequena no canto dizendo que o exemplo é ilustrativo: fale isso em voz alta, uma vez.

---

## 2. Janela de contexto · 1:40

**A cena mostra:** os blocos empilhando até o limite, e os de baixo caindo fora.

O que tem que ficar de pé:
- É tudo que ele consegue ler de uma vez: a conversa, os arquivos, as regras.
- Quando enche, o começo cai fora. E o que caiu, ele não sabe mais.
- Não é esquecimento, é que nunca mais entrou.

Esse é o momento de amarrar com a sua série: **é exatamente por isso que regra de projeto vai num `AGENTS.md` e não num recado no meio da conversa.** O arquivo entra de novo em toda tarefa. O recado some.

Se quiser, cita o construtor de `AGENTS.md` do vídeo de domingo aqui. Fica natural.

---

## 3. Embedding · 3:00

**A cena mostra:** as palavras espalhadas se juntando em grupos, e as linhas de "perto" e "longe".

Esse é o termo mais difícil dos nove. Vai devagar.

O que tem que ficar de pé:
- Cada palavra vira uma lista de números. Uma coordenada.
- Coisas com significado parecido caem perto umas das outras.
- Aí o computador consegue perguntar "o que é parecido com isso?" sem comparar letra.

A analogia que funciona: é um mapa onde o endereço é o significado. Gato e cachorro moram no mesmo bairro. Carro mora do outro lado da cidade.

**Não tente explicar como os números são calculados.** Não cabe, e ninguém precisa. O que importa é o efeito: distância vira semelhança.

Esse termo existe no vídeo para o próximo fazer sentido. Pode falar isso: "guarda essa ideia, porque o próximo depende dela."

---

## 4. RAG · 4:30

**A cena mostra:** a pergunta, a busca nos documentos, três trechos saindo, e a resposta com fonte.

O que tem que ficar de pé:
- RAG é buscar antes de responder.
- O modelo não aprendeu a resposta. Ele leu na hora, nos seus documentos.
- Por isso dá para responder sobre coisa que ele nunca viu no treino.

O exemplo bom: a política de férias da sua empresa não está no treino de modelo nenhum. Com RAG, está no documento, e ele lê.

E a parte que o pessoal mais confunde: **RAG não é treinar o modelo.** Nada muda dentro dele. Mudou só o que você colocou na frente dele na hora da pergunta.

Repara que a resposta na tela vem com "fonte: politica-ferias.md". Aponte isso. É a vantagem prática: dá para conferir.

---

## 5. Tool calling · 6:00

**A cena mostra:** o modelo dizendo que não tem relógio, o menu de ferramentas, o JSON que ele escreve, o valor real voltando.

Esse é o termo onde mora a maior confusão do vídeo inteiro. Vale insistir.

O que tem que ficar de pé:
- O modelo só sabe escrever texto. Ele não executa nada.
- Quando precisa de algo real, ele escreve um pedido: qual ferramenta e com quais dados.
- Quem executa é o programa em volta. O resultado volta, e aí ele responde.

Fala a frase inteira, devagar: **"ele não executa, ele pede."**

Por que isso importa na prática: é aí que mora a segurança. Se ele só pede, alguém decide se aquilo pode rodar. Toda a conversa sobre o que um agente pode ou não fazer começa nesse ponto.

---

## 6. MCP · 7:30

**A cena mostra:** o espaguete virando um barramento só, depois os três cartões.

O que tem que ficar de pé:
- Antes, cada app precisava de um conector feito na mão para cada ferramenta.
- MCP é um padrão aberto. Você escreve o servidor uma vez e qualquer app que fale MCP usa.

O número no canto faz o trabalho sozinho: com 3 apps e 4 ferramentas são **12 conectores** na mão, e viram **7 ligações** quando todo mundo fala o mesmo protocolo. Deixe a animação trocar o número antes de comentar. E repare que a conta cresce rápido: com 10 apps e 10 ferramentas seriam 100 contra 20.
- O servidor oferece três coisas: **tools** (funções que o modelo executa), **resources** (dados para ler) e **prompts** (fluxos prontos).

Os três nomes estão na tela em inglês de propósito, porque é assim que aparecem na documentação. Fala em português o que cada um é, mas use o nome em inglês, que é o que a pessoa vai encontrar depois.

A comparação que a própria especificação usa, e que você pode citar com segurança: **é a mesma ideia do LSP**, que fez editores de código pararem de implementar cada linguagem na mão.

Muita gente chama de "USB-C da IA". Você pode citar, é uma boa imagem, mas a do LSP é a que os autores usam.

---

## 7. Agente · 9:00

**A cena mostra:** o ciclo girando quatro voltas, a lista marcando, e a observação mudando a cada volta.

O que tem que ficar de pé:
- Agente não é uma resposta. É um ciclo: pensa, age, observa, decide de novo.
- Ele olha o resultado do que acabou de fazer e isso muda o próximo passo.
- Ele para quando o objetivo bate, não quando acaba o texto.

A diferença de uma frase, que está na tela: **chatbot dá uma volta e para. Agente dá voltas até bater o objetivo.**

E a parte honesta, que é a que ganha confiança: a vantagem do agente não é ser mais inteligente. É poder tentar de novo. Ele erra igual, só que vê o erro e corrige.

Aqui você fala da sua experiência com OpenCode. Esse é o termo do vídeo onde você tem mais autoridade. Use.

---

## 8. Skill · 10:20

**A cena mostra:** a prateleira de pastas, a tarefa chegando, e as três camadas acendendo em ordem.

O que tem que ficar de pé:
- Skill é uma pasta de instruções que ele abre só quando a tarefa pede.
- Carrega em três camadas: no início, só nome e descrição de todas, uns 100 tokens. Quando ativa, o `SKILL.md` inteiro. E os arquivos de dentro só quando aquele passo precisa.
- Por isso dá para ter dezenas de skills sem entupir a janela de contexto.

Amarra com o termo 2: **é conhecimento que fica fora da janela até precisar.** Essa é a sacada, e é o que diferencia skill de "colar tudo no prompt".

Você fez um vídeo de 5 skills open source em 03/12. Cita, mas de passagem.

---

## 9. Alucinação · 11:20

**A cena mostra:** duas respostas com a mesma cara de certeza, e os carimbos caindo depois.

Deixa os dois cartões na tela em silêncio por uns segundos antes de falar. A pergunta que o espectador faz sozinho é exatamente o ponto.

O que tem que ficar de pé:
- Os dois textos têm o mesmo tom de confiança. Só um está certo.
- Ele não sabe quando não sabe. Não existe um medidor interno de verdade.
- RAG e ferramenta reduzem muito. Não zeram.

A regra prática que você entrega: **pergunta com número, nome próprio e data é onde mais escorrega.** Se a resposta tem os três, confere.

Esse é o fecho natural do vídeo: depois de toda essa máquina, quem confere ainda é você.

---

## Onde pedir engajamento

**Dois pontos, não mais.**

Depois do termo 4 (RAG), quando a pessoa já teve duas vitórias seguidas e está se sentindo esperta:
> "Se até aqui já clareou alguma coisa, comenta qual termo você fingia que entendia. Eu começo: era embedding."

Admitir o seu funciona melhor do que pedir o deles.

No fim, depois do termo 9, na tela de encerramento:
> "Salva o vídeo. Quando aparecer um desses termos numa reunião, você volta aqui."

A tela de encerramento já traz SALVA, ENVIA e INSCREVE. Deixa ela em pé enquanto você fala.

---

## Pontos de corte

Se o vídeo estourar o tempo, corte nesta ordem:

1. **Embedding (termo 3).** É o mais difícil e o mais abstrato. Dá para explicar RAG sem ele, dizendo só "ele busca por significado, não por palavra igual".
2. **Token (termo 1).** Virou quase senso comum.

Não corte tool calling nem janela de contexto. São os dois que mais mudam a cabeça de quem assiste.

---

## Depois de gravar

Me manda a pasta e eu faço o de sempre: títulos A/B/C, descrição com capítulos reais tirados do seu áudio, tags e os prompts das capas. Os capítulos eu só consigo cravar depois de ouvir a gravação, porque o tempo que você gasta em cada termo nunca é o que está aqui.
