extends Node2D

const WORLD_SIZE: Vector2 = Vector2(1600, 900)



func _ready() -> void:
	_create_obstacle(Rect2(120, 100, 430, 170))
	_create_obstacle(Rect2(1050, 100, 410, 210))
	_create_obstacle(Rect2(120, 650, 360, 150))
	_create_obstacle(Rect2(1130, 650, 330, 150))
	_create_boundaries()
	queue_redraw()


func _draw() -> void:
	# Blockout geométrico temporário: não utiliza o mapa PNG enviado.
	draw_rect(Rect2(Vector2.ZERO, WORLD_SIZE), Color("687e68"))

	for x in range(0, int(WORLD_SIZE.x), 32):
		for y in range(0, int(WORLD_SIZE.y), 32):
			var tile_column: int = int(x / 32)
			var tile_row: int = int(y / 32)
			var shade: Color = Color("71866e") if ((tile_column + tile_row) % 2 == 0) else Color("6b8068")
			draw_rect(Rect2(x, y, 32, 32), shade)

	# Caminhos principais do protótipo.
	draw_rect(Rect2(0, 370, WORLD_SIZE.x, 132), Color("c4b99f"))
	draw_rect(Rect2(720, 0, 150, WORLD_SIZE.y), Color("c4b99f"))
	draw_rect(Rect2(0, 426, WORLD_SIZE.x, 3), Color("b2a68c"))
	draw_rect(Rect2(793, 0, 3, WORLD_SIZE.y), Color("b2a68c"))

	# Prédios ilustrativos, sem reproduzir ainda a arquitetura real do campus.
	_draw_building(Rect2(120, 100, 430, 170), Color("7d8d94"), "BLOCO DE TESTE A")
	_draw_building(Rect2(1050, 100, 410, 210), Color("8a8f98"), "BLOCO DE TESTE B")
	_draw_building(Rect2(120, 650, 360, 150), Color("9b876c"), "ÁREA DE TESTE C")
	_draw_building(Rect2(1130, 650, 330, 150), Color("8a8f98"), "ÁREA DE TESTE D")

	# Canteiros e árvores simples para dar escala ao cenário.
	var tree_positions: Array[Vector2] = [
		Vector2(620, 330), Vector2(980, 330), Vector2(620, 545),
		Vector2(980, 545), Vector2(50, 580), Vector2(1530, 580)
	]
	for tree_position in tree_positions:
		_draw_tree(tree_position)

	var font: Font = ThemeDB.fallback_font
	if font != null:
		draw_string(font, Vector2(735, 415), "PÁTIO CENTRAL — ÁREA DE PROTÓTIPO", HORIZONTAL_ALIGNMENT_LEFT, -1, 12, Color("4a5149"))


func _draw_building(rect: Rect2, wall_color: Color, label: String) -> void:
	draw_rect(Rect2(rect.position + Vector2(0, 8), rect.size), Color("48535b"))
	draw_rect(rect, wall_color)
	draw_rect(Rect2(rect.position + Vector2(0, 0), Vector2(rect.size.x, 16)), Color("4c5961"))
	draw_rect(Rect2(rect.position + Vector2(12, 32), Vector2(rect.size.x - 24, 3)), Color(1, 1, 1, 0.16))
	for window_x in range(int(rect.position.x + 28), int(rect.end.x - 20), 54):
		draw_rect(Rect2(window_x, rect.position.y + 48, 26, 30), Color("a9c3c7"))
		draw_rect(Rect2(window_x + 2, rect.position.y + 50, 22, 26), Color("6b8d98"))
	draw_rect(Rect2(rect.position.x + rect.size.x / 2.0 - 22, rect.end.y - 34, 44, 34), Color("48535b"))
	var font: Font = ThemeDB.fallback_font
	if font != null:
		draw_string(font, rect.position + Vector2(12, rect.size.y - 12), label, HORIZONTAL_ALIGNMENT_LEFT, -1, 10, Color("f0eee5"))


func _draw_tree(center: Vector2) -> void:
	draw_rect(Rect2(center + Vector2(-3, 1), Vector2(6, 18)), Color("72583e"))
	draw_rect(Rect2(center + Vector2(-12, -12), Vector2(24, 19)), Color("3f6848"))
	draw_rect(Rect2(center + Vector2(-8, -16), Vector2(16, 8)), Color("527c55"))


func _create_obstacle(rect: Rect2) -> void:
	var body: StaticBody2D = StaticBody2D.new()
	body.position = rect.position + rect.size / 2.0
	var collision: CollisionShape2D = CollisionShape2D.new()
	var shape: RectangleShape2D = RectangleShape2D.new()
	shape.size = rect.size
	collision.shape = shape
	body.add_child(collision)
	add_child(body)


func _create_boundaries() -> void:
	_create_obstacle(Rect2(-40, 0, 40, WORLD_SIZE.y))
	_create_obstacle(Rect2(WORLD_SIZE.x, 0, 40, WORLD_SIZE.y))
	_create_obstacle(Rect2(0, -40, WORLD_SIZE.x, 40))
	_create_obstacle(Rect2(0, WORLD_SIZE.y, WORLD_SIZE.x, 40))
