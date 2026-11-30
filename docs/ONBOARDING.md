# Introdução: catraca, porteiro e cadastro

Área **isolada** (não usa o mapa principal nem o exterior da portaria) que apresenta o cadastro inicial e a
criação do personagem. Ainda **não está conectada** ao mapa principal.

## Como testar
Menu principal → **"Testar: introdução (cadastro)"**. Ou: `GameState.pending_level = "res://scenes/onboarding/registration_area.tscn"`
antes de carregar `scenes/game.tscn`. Controles normais (WASD, E).

## Sequência
1. Você aparece no saguão, perto da porta de vidro. Balcão do porteiro à esquerda, 3 catracas no centro, sala de cadastro à direita (placa "CADASTRO").
2. Interagir com uma catraca: **acesso negado** (LED vermelho piscando, "X" na tela, som de erro, aviso).
3. O porteiro (atrás do balcão): **exclamação** sobre a cabeça, vira-se para você, a exclamação some quando a conversa começa.
   Diálogo: "Ei! Você ainda não fez seu cadastro?" / "Entre na sala à sua direita...".
4. Na sala, usar o **terminal** abre o criador: nome, gênero, tom de pele, cabelo, cor do cabelo e roupa, com prévia (corpo girável + rosto).
5. Confirmar: valida o nome, salva, mostra **"Cadastro realizado com sucesso!"** e o porteiro avisa pelo interfone que a catraca já libera.
6. Voltar à catraca: o cadastro é reconhecido, **luz verde**, tela OK, braço levantado, passagem livre. Atravessar registra o fim da sequência.

## Estados (`RegistrationSequence`)
`pending → blocked → alerted → registering → registered → granted`. Só as transições da tabela `ALLOWED` são aceitas
(ex.: o terminal não abre antes do aviso; o cadastro não repete; a catraca não libera sem cadastro).
O estado vive em `GameState.flags` (`onb_state`, `onb_alerted`, `onb_registered`, `onb_granted`, `onb_crossed`) → é salvo
pelo `SaveSystem` e usado pelos diálogos (`porteiro_cadastro` muda de fala conforme a etapa).
A catraca **confere o cadastro real** (`PlayerProfile.is_registered()`), não só o estado: adulterar a flag não libera.
Cancelar o criador (Esc) não grava nada e volta a `alerted`. Salvar no meio: `registering` volta a `alerted`, `blocked` volta a `pending`.

## Dados do personagem (`PlayerProfile`, autoload)
Nome, aparência (`gender, skin, hair, hair_color, outfit`) e `registered`. Salvo em `user://savegame.json` (chave `profile`,
saves antigos sem ela carregam normalmente). `GameState.player_name` é atualizado (usado pelos diálogos). Qualquer cena pega a
aparência por `PlayerProfile.walk_texture()` / `run_texture()` / `face_texture(emoção)`: o jogador do mapa, o corredor do atletismo,
o rosto nos diálogos e o retrato do perfil já usam.

## Personagem modular (`CharacterComposer`)
Camadas separadas por molde (`walk` 64x96, `run` 80x24, `face` 192x48): `body_<gênero>`, `outfit_<roupa>_<forma>`, `hair_<estilo>`
em `assets/characters/parts/<molde>/`. Compostas **em tempo de execução**: pele e cabelo usam cores-família (vermelho/verde puros)
recoloridas pelas escolhas; o contorno é refeito sobre a união; resultado em cache. Sem sprite por combinação (5 tons × 7 cores × 7 cabelos
× 5 roupas × 3 corpos = milhares de combinações a partir de ~60 PNGs).
Opções iniciais: 3 gêneros, 5 tons de pele, 7 estilos (curto, raspado, chanel, longo, cacheado, coque, rabo), 7 cores, 5 roupas
(farda do IFRN, moletom, camiseta e bermuda, jaqueta azul/verde).
**Adicionar opção:** colocar os PNGs das 3 camadas em `parts/` + entrada em `data/character_parts.json` (o criador lista sozinho).
Acessórios futuros: nova camada no mesmo molde (basta incluir na lista de camadas do compositor).

## Arquivos
`scenes/onboarding/{registration_area,registration_room,character_creator}.tscn` · `scripts/onboarding/{registration_sequence,turnstile,
registration_terminal,registration_room,character_creator}.gd` · `scripts/characters/{player_profile,character_composer}.gd` ·
`data/character_parts.json`, `data/dialogues/porteiro_cadastro*.json`, `data/dialogues/porteiro_interfone.json` ·
arte: `tools/art/{parts,onboarding}.py` (props em `assets/onboarding/`, sons em `assets/audio/sfx/`) · `tools/build_onboarding.py`.

## Fora do escopo
Matrícula real, documentos, integração externa, outros funcionários, conexão com o mapa principal, acessórios (estrutura pronta).

## Conexão com o exterior da portaria
`scenes/levels/portaria_exterior.tscn` (gerada por `tools/build_portaria.py`; arte por `tools/art/portaria_exterior.py`,
partindo de `assets/maps/portaria_base.png`, a arte original preservada). O jogador começa na calçada; o porteiro (NPC) fica
ao lado da guarita. Entrar pela **abertura esquerda** da portaria (depois da guarita e do bloco azul) aciona a `AreaTransition`
`EntradaPortaria` → `registration_area.tscn` (fade curto, aparece junto à porta). A `SaidaPortaria` na porta do saguão volta
à calçada. O menu "Testar: introdução" agora começa no exterior. A mecânica de cadastro/catraca não foi alterada.
Museu e grades: referência em `docs/portaria_referencia_museu.png`. O vão do muro vermelho virou portão fechado (com colisão).
