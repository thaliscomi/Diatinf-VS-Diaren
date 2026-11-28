# Decisões técnicas e de produção

| Tema | Decisão inicial | Motivo / observação |
|---|---|---|
| Nome de trabalho | DVD — Diretoria vs Diretoria | Nome pedido anteriormente como sigla de trabalho; título comercial continua em aberto. |
| Engine | Godot 4.7.2 Stable | Versão estável oficial verificada em 26/11/2026; 4.8 ainda aparece como beta. |
| Linguagem | GDScript | Definida no GDD. |
| Plataforma inicial | PC | Definida no GDD. |
| Perspectiva | 2D top-down | Definida no GDD. |
| Resolução lógica | 640×360 | Proporção 16:9 com espaço suficiente para HUD e cenário. |
| Janela de teste | 1280×720 | Escala 2× da resolução lógica. |
| Renderizador | GL Compatibility | Prioriza compatibilidade ampla para um jogo 2D. |
| Filtro | Nearest / pixel snapping | Evita suavização de pixels na arte final. |
| Código | Scripts separados por domínio | Facilita expansão e revisão sem concentrar tudo em uma cena. |
| Mapa enviado | Não utilizado | O PNG enviado foi explicitamente descartado para a nova direção visual. |
| Arte atual | Formas geométricas de blockout | Serve apenas para validar escala, câmera e fluxo; não é arte final nem representação fiel do CNAT. |
| Nomes dos personagens | Provisórios | As fichas dizem “a definir”; não converter em nomes finais sem revisão da equipe. |

## Direção de arte — hipótese de trabalho

A arte final ainda não está fechada no GDD. A base começa com uma pixel art legível, contornos simples, paleta controlada e leitura clara de personagens/objetos em escala pequena. Vamos gerar e revisar os elementos visuais originais individualmente, em vez de tentar reutilizar o mapa antigo como imagem de fundo.
