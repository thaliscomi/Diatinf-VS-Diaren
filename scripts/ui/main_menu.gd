extends Control


func _ready() -> void:
	_build_interface()


func _build_interface() -> void:
	var background: ColorRect = ColorRect.new()
	background.color = Color("151e24")
	background.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(background)

	var decoration: ColorRect = ColorRect.new()
	decoration.color = Color("b65a3c")
	decoration.position = Vector2(0, 0)
	decoration.size = Vector2(8, 360)
	add_child(decoration)

	var center: CenterContainer = CenterContainer.new()
	center.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(center)

	var panel: PanelContainer = PanelContainer.new()
	panel.custom_minimum_size = Vector2(360, 270)
	var panel_style: StyleBoxFlat = StyleBoxFlat.new()
	panel_style.bg_color = Color("202d35")
	panel_style.border_color = Color("40515a")
	panel_style.set_border_width_all(1)
	panel_style.set_corner_radius_all(8)
	panel_style.content_margin_left = 28
	panel_style.content_margin_right = 28
	panel_style.content_margin_top = 24
	panel_style.content_margin_bottom = 24
	panel.add_theme_stylebox_override("panel", panel_style)
	center.add_child(panel)

	var layout: VBoxContainer = VBoxContainer.new()
	layout.add_theme_constant_override("separation", 10)
	panel.add_child(layout)

	var eyebrow: Label = Label.new()
	eyebrow.text = "UM RPG INVESTIGATIVO NO IFRN CNAT"
	eyebrow.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	eyebrow.add_theme_color_override("font_color", Color("b7c1c3"))
	eyebrow.add_theme_font_size_override("font_size", 10)
	layout.add_child(eyebrow)

	var title: Label = Label.new()
	title.text = "DVD"
	title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	title.add_theme_color_override("font_color", Color("f2eee4"))
	title.add_theme_font_size_override("font_size", 46)
	layout.add_child(title)

	var subtitle: Label = Label.new()
	subtitle.text = "DIRETORIA VS DIRETORIA"
	subtitle.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	subtitle.add_theme_color_override("font_color", Color("d7a16c"))
	subtitle.add_theme_font_size_override("font_size", 12)
	layout.add_child(subtitle)

	var spacer: Control = Control.new()
	spacer.custom_minimum_size.y = 8
	layout.add_child(spacer)

	var start_button: Button = Button.new()
	start_button.text = "INICIAR PROTÓTIPO"
	start_button.custom_minimum_size = Vector2(0, 42)
	start_button.pressed.connect(_on_start_pressed)
	layout.add_child(start_button)

	var quit_button: Button = Button.new()
	quit_button.text = "SAIR"
	quit_button.custom_minimum_size = Vector2(0, 34)
	quit_button.pressed.connect(_on_quit_pressed)
	layout.add_child(quit_button)

	var footer: Label = Label.new()
	footer.text = "VERSÃO 0.1 • BLOQUEIO VISUAL PROVISÓRIO"
	footer.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	footer.add_theme_color_override("font_color", Color("8b9a9f"))
	footer.add_theme_font_size_override("font_size", 9)
	layout.add_child(footer)


func _on_start_pressed() -> void:
	GameState.start_new_game()
	get_tree().change_scene_to_file("res://scenes/game.tscn")


func _on_quit_pressed() -> void:
	get_tree().quit()
