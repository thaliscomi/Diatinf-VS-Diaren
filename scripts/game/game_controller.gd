extends Node2D

const PLAYER_SCENE: PackedScene = preload("res://scenes/player/player.tscn")
const INTERACTABLE_SCENE: PackedScene = preload("res://scenes/world/interactable.tscn")
const HUD_SCENE: PackedScene = preload("res://scenes/ui/game_hud.tscn")

const INTERACTION_DISTANCE: float = 42.0

var _player: CharacterBody2D
var _hud: CanvasLayer
var _current_target: Interactable


func _ready() -> void:
	_player = PLAYER_SCENE.instantiate() as CharacterBody2D
	_player.position = Vector2(800, 500)
	add_child(_player)

	_hud = HUD_SCENE.instantiate() as CanvasLayer
	add_child(_hud)
	_hud.main_menu_requested.connect(_return_to_menu)

	_create_prototype_interactables()


func _process(_delta: float) -> void:
	if _hud == null:
		return

	if _hud.is_message_open():
		if Input.is_action_just_pressed("interact"):
			_hud.close_message()
		return

	if Input.is_action_just_pressed("pause"):
		_hud.toggle_pause()
		return

	_current_target = _find_nearest_interactable()
	if _current_target != null:
		_hud.set_interaction_prompt("E  •  %s" % _current_target.display_name)
	else:
		_hud.set_interaction_prompt("")

	if Input.is_action_just_pressed("interact") and _current_target != null:
		_interact_with(_current_target)


func _find_nearest_interactable() -> Interactable:
	var nearest: Interactable = null
	var nearest_distance: float = INTERACTION_DISTANCE
	for node in get_tree().get_nodes_in_group("interactables"):
		if not is_instance_valid(node) or not (node is Interactable):
			continue
		var candidate: Interactable = node as Interactable
		var distance: float = _player.global_position.distance_to(candidate.global_position)
		if distance < nearest_distance:
			nearest_distance = distance
			nearest = candidate
	return nearest


func _interact_with(target: Interactable) -> void:
	if target.interaction_kind == "clue":
		var was_new: bool = GameState.discover_clue(target.object_id)
		var suffix: String = "\n\nRegistro adicionado ao protótipo de investigação." if was_new else "\n\nVocê já examinou este objeto."
		_hud.show_message(target.display_name, target.description + suffix)
	else:
		_hud.show_message(target.display_name, target.description)


func _create_prototype_interactables() -> void:
	var npc: Interactable = INTERACTABLE_SCENE.instantiate() as Interactable
	npc.position = Vector2(900, 490)
	npc.configure(
		"npc_test_student",
		"Estudante de teste",
		"Olá! Esta conversa é provisória e serve apenas para validar a interação com NPCs. A história e os diálogos oficiais serão implementados depois.",
		"npc",
		Color("557b91")
	)
	add_child(npc)

	var clue: Interactable = INTERACTABLE_SCENE.instantiate() as Interactable
	clue.position = Vector2(700, 500)
	clue.configure(
		"prototype_note",
		"Anotação de teste",
		"Este objeto não é uma pista oficial da história. Ele existe somente para testar inspeção, descoberta e registro de evidências.",
		"clue",
		Color("d5a85d")
	)
	add_child(clue)


func _return_to_menu() -> void:
	get_tree().change_scene_to_file("res://scenes/main_menu.tscn")
