# Estado do projeto

## Regra de reinício

O desenvolvimento atual começa do zero. Nada marcado como finalizado, implementado ou em desenvolvimento no README antigo é tratado como pronto. O README anterior continua disponível no histórico Git do repositório. Seus status antigos servem apenas como memória histórica; o GDD e as fichas de personagens continuam servindo como documentos de referência.

## Marco 0.1 — fundação técnica

Implementado nesta base:

- Projeto Godot 4.7.2, GDScript e renderização GL Compatibility.
- Menu inicial com iniciar e sair.
- Cena de protótipo com cenário geométrico temporário.
- Personagem provisório com movimentação em quatro direções e diagonais.
- Câmera seguindo o jogador e limites de cenário.
- Interação contextual por proximidade.
- NPC de teste com mensagem provisória.
- Objeto de teste com registro local de descoberta.
- HUD com objetivo e tampinhas.
- Menu de pausa e retorno ao menu.
- Estado global inicial para moedas, pistas e afinidade.
- Estrutura de documentação e fichas organizadas em JSON/Markdown.

## Ainda não implementado

- Arte definitiva, spritesheets, tilesets e mapa final.
- Layout fiel do IFRN CNAT; o blockout atual não representa um mapa aprovado.
- Diálogos ramificados, condições por afinidade e presentes.
- Missões, inventário e economia completa.
- Quadro de pistas com conexões manuais.
- Ciclo de tempo/dias, rotinas de NPC e reputação.
- Minigames, áudio, salvamento e carregamento.
- História por capítulos e elenco completo.

## Verificação

A estrutura foi revisada estaticamente. O ambiente de criação não possui o executável do Godot, portanto ainda não foi possível abrir a cena nem executar o projeto em modo headless. A primeira ação após abrir no Godot deve ser executar o projeto e corrigir eventuais diferenças de parsing/importação da versão local.
