class_name AreaTransition
extends Area2D
## Passagem entre áreas (ex.: calçada da portaria <-> saguão de cadastro). O jogador atravessa a zona e a cena
## de jogo recarrega a fase de destino com um fade curto. Reaproveita o caminho do Game (pending_level +
## start_from_save + player_position): o estado (cadastro, inventário, relógio) vive nos autoloads e continua.
## Zona: Area2D (máscara 2 = jogador) com um CollisionShape2D.

signal triggered(target: String)

@export_file("*.tscn") var target_level: String = ""
## Onde o jogador reaparece no destino. Vazio (0,0) = usa o PlayerSpawn da fase de destino.
@export var target_position: Vector2 = Vector2.ZERO
@export var fade_seconds: float = 0.25
## Testes desligam a troca real de cena.
@export var scene_changes_enabled: bool = true

var last_request: String = ""
var _busy: bool = false


func _ready() -> void:
    collision_layer = 0
    collision_mask = 2
    monitoring = true
    body_entered.connect(_on_body_entered)


func _on_body_entered(body: Node) -> void:
    if _busy or target_level == "" or not body.is_in_group("player"):
        return
    if not GameState.is_exploring():
        return
    _busy = true
    GameState.pending_level = target_level
    GameState.start_from_save = target_position != Vector2.ZERO
    GameState.player_position = target_position
    last_request = target_level
    triggered.emit(target_level)
    GameState.set_mode(GameState.Mode.CUTSCENE)  # trava o movimento durante o fade
    if not scene_changes_enabled:
        return
    var layer := CanvasLayer.new()
    layer.layer = 50
    var veil := ColorRect.new()
    veil.color = Color(0, 0, 0, 0)
    veil.set_anchors_preset(Control.PRESET_FULL_RECT)
    veil.mouse_filter = Control.MOUSE_FILTER_IGNORE
    layer.add_child(veil)
    get_tree().root.add_child(layer)
    var tw := create_tween()
    tw.tween_property(veil, "color:a", 1.0, fade_seconds)
    await tw.finished
    get_tree().change_scene_to_file("res://scenes/game.tscn")
    layer.queue_free()
