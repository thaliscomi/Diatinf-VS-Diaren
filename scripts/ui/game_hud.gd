extends CanvasLayer

signal main_menu_requested

var _prompt_label: Label
var _coins_label: Label
var _message_panel: PanelContainer
var _message_title: Label
var _message_body: Label
var _pause_panel: PanelContainer
var _message_is_open: bool = false


func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	_build_hud()
	set_coins(GameState.coins)
	GameState.coins_changed.connect(set_coins)


func _unhandled_input(event: InputEvent) -> void:
	if event.is_action_pressed("pause") and _pause_panel != null and is_instance_valid(_pause_panel):
		_resume_game()
		get_viewport().set_input_as_handled()


func _build_hud() -> void:
	var root: Control = Control.new()
	root.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(root)

	var top_panel: PanelContainer = PanelContainer.new()
	top_panel.position = Vector2(12, 12)
	top_panel.custom_minimum_size = Vector2(230, 48)
	top_panel.size = Vector2(230, 48)
	root.add_child(top_panel)

	var top_style: StyleBoxFlat = StyleBoxFlat.new()
	top_style.bg_color = Color(0.08, 0.12, 0.14, 0.92)
	top_style.border_color = Color("61716e")
	top_style.set_border_width_all(1)
	top_style.set_corner_radius_all(4)
	top_style.content_margin_left = 10
	top_style.content_margin_right = 10
	top_style.content_margin_top = 5
	top_style.content_margin_bottom = 5
	top_panel.add_theme_stylebox_override("panel", top_style)

	var top_layout: VBoxContainer = VBoxContainer.new()
	top_layout.add_theme_constant_override("separation", 1)
	top_panel.add_child(top_layout)

	var mission_label: Label = Label.new()
	mission_label.text = "OBJETIVO  Conheça a área de teste"
	mission_label.add_theme_font_size_override("font_size", 10)
	mission_label.add_theme_color_override("font_color", Color("f1eee2"))
	top_layout.add_child(mission_label)

	_coins_label = Label.new()
	_coins_label.text = "Tampinhas: 12"
	_coins_label.add_theme_font_size_override("font_size", 10)
	_coins_label.add_theme_color_override("font_color", Color("e5c58d"))
	top_layout.add_child(_coins_label)

	var controls_label: Label = Label.new()
	controls_label.text = "WASD / setas: mover    E: interagir    ESC: pausa"
	controls_label.position = Vector2(12, 332)
	controls_label.add_theme_font_size_override("font_size", 9)
	controls_label.add_theme_color_override("font_color", Color("f1eee2"))
	root.add_child(controls_label)

	_prompt_label = Label.new()
	_prompt_label.position = Vector2(0, 300)
	_prompt_label.size = Vector2(640, 22)
	_prompt_label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	_prompt_label.add_theme_font_size_override("font_size", 12)
	_prompt_label.add_theme_color_override("font_color", Color("fff1ce"))
	root.add_child(_prompt_label)

	_message_panel = PanelContainer.new()
	_message_panel.position = Vector2(90, 220)
	_message_panel.size = Vector2(460, 100)
	_message_panel.visible = false
	root.add_child(_message_panel)

	var message_style: StyleBoxFlat = StyleBoxFlat.new()
	message_style.bg_color = Color("202d35")
	message_style.border_color = Color("d7a16c")
	message_style.set_border_width_all(1)
	message_style.set_corner_radius_all(5)
	message_style.content_margin_left = 14
	message_style.content_margin_right = 14
	message_style.content_margin_top = 9
	message_style.content_margin_bottom = 9
	_message_panel.add_theme_stylebox_override("panel", message_style)

	var message_layout: VBoxContainer = VBoxContainer.new()
	message_layout.add_theme_constant_override("separation", 5)
	_message_panel.add_child(message_layout)

	_message_title = Label.new()
	_message_title.add_theme_font_size_override("font_size", 13)
	_message_title.add_theme_color_override("font_color", Color("e8b77d"))
	message_layout.add_child(_message_title)

	_message_body = Label.new()
	_message_body.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	_message_body.add_theme_font_size_override("font_size", 11)
	_message_body.add_theme_color_override("font_color", Color("f1eee2"))
	message_layout.add_child(_message_body)

	var message_hint: Label = Label.new()
	message_hint.text = "Pressione E para fechar"
	message_hint.horizontal_alignment = HORIZONTAL_ALIGNMENT_RIGHT
	message_hint.add_theme_font_size_override("font_size", 9)
	message_hint.add_theme_color_override("font_color", Color("9aabae"))
	message_layout.add_child(message_hint)


func set_coins(new_total: int) -> void:
	if _coins_label != null:
		_coins_label.text = "Tampinhas: %d" % new_total


func set_interaction_prompt(text: String) -> void:
	if _prompt_label != null:
		_prompt_label.text = text


func show_message(title: String, body: String) -> void:
	_message_title.text = title
	_message_body.text = body
	_message_panel.visible = true
	_message_is_open = true
	_prompt_label.text = ""


func close_message() -> void:
	_message_panel.visible = false
	_message_is_open = false


func is_message_open() -> bool:
	return _message_is_open


func toggle_pause() -> void:
	if _message_is_open:
		return
	if _pause_panel != null and is_instance_valid(_pause_panel):
		_resume_game()
	else:
		_open_pause_menu()


func _open_pause_menu() -> void:
	get_tree().paused = true
	var root: Control = get_child(0) as Control
	_pause_panel = PanelContainer.new()
	_pause_panel.set_anchors_and_offsets_preset(Control.PRESET_CENTER)
	_pause_panel.position = Vector2(-130, -75)
	_pause_panel.custom_minimum_size = Vector2(260, 150)
	_pause_panel.size = Vector2(260, 150)
	_pause_panel.process_mode = Node.PROCESS_MODE_ALWAYS
	root.add_child(_pause_panel)

	var style: StyleBoxFlat = StyleBoxFlat.new()
	style.bg_color = Color("202d35")
	style.border_color = Color("d7a16c")
	style.set_border_width_all(1)
	style.set_corner_radius_all(5)
	style.content_margin_left = 16
	style.content_margin_right = 16
	style.content_margin_top = 12
	style.content_margin_bottom = 12
	_pause_panel.add_theme_stylebox_override("panel", style)

	var layout: VBoxContainer = VBoxContainer.new()
	layout.add_theme_constant_override("separation", 8)
	_pause_panel.add_child(layout)

	var title: Label = Label.new()
	title.text = "PAUSADO"
	title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	layout.add_child(title)

	var continue_button: Button = Button.new()
	continue_button.text = "Continuar"
	continue_button.pressed.connect(_resume_game)
	layout.add_child(continue_button)

	var menu_button: Button = Button.new()
	menu_button.text = "Voltar ao menu"
	menu_button.pressed.connect(_return_to_menu)
	layout.add_child(menu_button)


func _resume_game() -> void:
	if _pause_panel != null and is_instance_valid(_pause_panel):
		_pause_panel.queue_free()
	_pause_panel = null
	get_tree().paused = false


func _return_to_menu() -> void:
	get_tree().paused = false
	main_menu_requested.emit()
