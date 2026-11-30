# Changelog
## [Não lançado] — dev-reinicio
- Reinício: remove protótipo com mapa SVG e script único.
- Adiciona base de mecânicas sem mapa (ver docs/DEVELOPMENT_STATUS.md), conteúdo em JSON e teste de fumaça headless.
- Assets: sprites de personagens, facesets e ícones de itens (tools/generate_assets.py) integrados ao jogador, NPCs, diálogo, inventário, loja e HUD.
- Arte completa da etapa 1: tileset do campus, 28 props (portão animado), itens, UI 9-slice com fonte bitmap própria, facesets com emoções, efeitos, menu ilustrado, luz por período do dia (ver ART_ASSET_PLAN.md).
- Mundo: entidades com origem nos pés e y-sort; jogador com sombra, respiração e poeira; indicadores de interação (balão, brilho, cadeado); fita zebrada em áreas restritas.
- Ferramentas: build_all.sh, build_sandbox.py, build_tileset.gd, build_theme.gd, audit_assets.py, tests/screenshots.tscn.
- Minigame de atletismo: portal de entrada no mapa principal (extensão à direita), cena própria com pista, corrida por toques, contagem/HUD/resultado, recompensa única em tampinhas (limite diário), retorno ao mapa preservando a partida. Ver docs/ATHLETICS_MINIGAME.md.
- Introdução: área isolada de cadastro (catraca com estados, porteiro reativo, sala de cadastro), criador de personagem modular (corpo/cabelo/roupa em camadas, composição em tempo de execução), `PlayerProfile` persistente usado em todas as cenas, efeitos sonoros. Ver docs/ONBOARDING.md.

## Portaria exterior
- Exterior da portaria finalizado a partir da arte existente: Museu de Minérios, grades à esquerda, portão no vão do muro e sombreamento discreto.
- Nova fase `portaria_exterior` com colisões, porteiro na calçada e entrada pela esquerda ligada à área de cadastro (`AreaTransition`); saída de volta na porta do saguão.
