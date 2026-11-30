class_name Turnstile
extends Interactable
## Catraca da portaria. Estados visuais: espera, negado (LED vermelho piscando + tela "X" + som) e
## liberado (LED verde + tela "OK" + braço levantado + passagem livre).
## A catraca NÃO decide sozinha: avisa o RegistrationSequence (`used`), mas também confere o cadastro
## real (PlayerProfile.is_registered()) antes de liberar.
## Estrutura: Turnstile (Area2D, zona de uso) -> Frame (StaticBody2D: corpo e poste) e Blocker (StaticBody2D: braço).

signal used(turnstile: Turnstile)

const FRAME_IDLE := 0
const FRAME_DENY_A := 1
const FRAME_DENY_B := 2
const FRAME_GRANT := 3

var is_open: bool = false
var _spr: Sprite2D
var _audio: AudioStreamPlayer
var _blink: Tween


func _ready() -> void:
    display_name = "Catraca"
    prompt = "Passar"
    debug_visual = false
    add_to_group("onb_turnstile")
    var tex := Assets.onboarding("catraca_estados")
    if tex != null:
        _spr = Sprite2D.new()
        _spr.texture = tex
        _spr.hframes = 4
        _spr.centered = false
        _spr.offset = Vector2(-16, -40)
        add_child(_spr)
        move_child(_spr, 0)
    _audio = AudioStreamPlayer.new()
    add_child(_audio)
    super()


func interact(_player: Node) -> void:
    if not is_open:
        used.emit(self)


func _play(sfx: String) -> void:
    var s := Assets.sfx(sfx)
    if s != null and _audio != null:
        _audio.stream = s
        _audio.play()


## Acesso negado: luz vermelha piscando, "X" na tela, som de erro e mensagem.
func deny() -> void:
    if is_open:
        return
    _play("acesso_negado")
    EventBus.toast.emit("ACESSO NEGADO - cadastro não encontrado", "warn")
    if _spr == null:
        return
    if _blink != null:
        _blink.kill()
    _spr.frame = FRAME_DENY_A
    _blink = create_tween()
    for i in 3:
        _blink.tween_callback(func() -> void: _spr.frame = FRAME_DENY_A)
        _blink.tween_interval(0.22)
        _blink.tween_callback(func() -> void: _spr.frame = FRAME_DENY_B)
        _blink.tween_interval(0.22)
    _blink.tween_callback(func() -> void: _spr.frame = FRAME_IDLE)


## Acesso autorizado. Só abre se o cadastro existir de verdade.
func grant() -> bool:
    if not PlayerProfile.is_registered():
        deny()
        return false
    set_open(true)
    _play("acesso_liberado")
    EventBus.toast.emit("ACESSO AUTORIZADO - bem-vindo(a), %s!" % PlayerProfile.player_name, "quest")
    return true


func set_open(value: bool) -> void:
    is_open = value
    if _blink != null:
        _blink.kill()
    if _spr != null:
        _spr.frame = FRAME_GRANT if value else FRAME_IDLE
    var blocker := get_node_or_null("Blocker/CollisionShape2D") as CollisionShape2D
    if blocker != null:
        blocker.set_deferred("disabled", value)
    set_focused(false)
    refresh_visuals()


func can_interact() -> bool:
    return not is_open and super()
