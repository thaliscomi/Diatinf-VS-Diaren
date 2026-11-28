# DVD — Diretoria vs Diretoria

Projeto reiniciado do zero: RPG investigativo 2D top-down em pixel art, ambientado no IFRN Campus Natal Central (CNAT).

> **Estado atual:** fundação técnica 0.1. O cenário e os objetos atuais são blockout/protótipos; não representam a arte final nem um mapa aprovado do campus.

## Visão do jogo

O GDD descreve a jornada de um(a) calouro(a) que investiga um mistério próximo ao auditório central do CNAT junto com três outros calouros, um de cada diretoria. O jogador explora o campus, conversa com alunos e servidores, constrói relações, coleta informações e conecta evidências para entender o que está acontecendo.

A experiência combina clima escolar leve e humor com mistério. A mecânica central é investigação, não combate: observar o cenário, interpretar relatos, conquistar confiança, perceber contradições e organizar pistas.

## Tecnologias

- Godot Engine **4.7.2 Stable**
- GDScript
- PC como plataforma inicial
- Resolução lógica: 640×360 (janela de teste 1280×720)
- Renderizador GL Compatibility

## Abrir o projeto

Siga `docs/START_HERE.md`. Instale a versão Standard do Godot 4.7.2 (GDScript) e importe `project.godot` pelo Project Manager.

## Controles do protótipo

| Ação | Teclas |
|---|---|
| Mover | WASD ou setas |
| Interagir / fechar mensagem | E ou Enter |
| Pausar | Esc |

## Estrutura

```text
project.godot
scenes/             Cenas do menu, jogo, jogador, HUD e objetos
scripts/autoload/   Estado global
scripts/game/       Orquestração da cena jogável
scripts/player/     Controle do jogador
scripts/ui/         Menu e HUD
scripts/world/      Cenário provisório e objetos interativos
data/               Dados estruturados de personagens
assets/             Futuras artes, áudio e interface originais
docs/               GDD operacional, decisões, status e roadmap
```

## Documentos de referência

- `docs/PROJECT_STATUS.md`: o que realmente existe e o que ainda não existe.
- `docs/ROADMAP.md`: próximas etapas e critérios de conclusão.
- `docs/DECISIONS.md`: decisões técnicas e visuais iniciais.
- `docs/CHARACTERS.md` e `data/characters.json`: fichas recebidas transcritas, mantendo nomes provisórios e campos abertos.

## Regra do reinício

O README antigo permanece recuperável pelo histórico de commits do Git. **Nenhuma mecânica marcada como pronta no projeto antigo é considerada concluída nesta versão.** O desenvolvimento atual começa do zero; só será considerado implementado o que estiver no código atual e tiver sido testado.

## Próximo marco

Substituir o blockout geométrico por uma primeira área original em pixel art, feita com sprites e tilesets gerados e revisados especificamente para o jogo. O PNG antigo do mapa não é utilizado.
