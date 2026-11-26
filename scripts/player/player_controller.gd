extends CharacterBody2D

@export var move_speed: float = 92.0

var facing_direction: Vector2 = Vector2.DOWN
var _last_direction: Vector2 = Vector2.ZERO


func _ready() -> void:
	var camera: Camera2D = get_node_or_null("Camera2D") as Camera2D
	if camera != null:
		camera.make_current()


func _physics_process(_delta: float) -> void:
	var input_direction: Vector2 = Input.get_vector(
		"move_left", "move_right", "move_up", "move_down"
	)
	if input_direction != Vector2.ZERO:
		facing_direction = input_direction
		velocity = input_direction * move_speed
	else:
		velocity = Vector2.ZERO

	move_and_slide()
	if input_direction != _last_direction:
		_last_direction = input_direction
		queue_redraw()


func _draw() -> void:
	# Personagem provisório desenhado por código; será substituído por sprites originais.
	var skin: Color = Color("e3b58e")
	var hair: Color = Color("4b3028")
	var shirt: Color = Color("d6dce0")
	var trousers: Color = Color("33475b")
	var shoes: Color = Color("252a31")

	draw_rect(Rect2(-7, -2, 14, 13), Color(0.0, 0.0, 0.0, 0.22))
	draw_rect(Rect2(-5, -12, 10, 9), hair)
	draw_rect(Rect2(-4, -10, 8, 7), skin)
	draw_rect(Rect2(-5, -3, 10, 9), shirt)
	draw_rect(Rect2(-5, 5, 4, 6), trousers)
	draw_rect(Rect2(1, 5, 4, 6), trousers)
	draw_rect(Rect2(-6, 10, 5, 3), shoes)
	draw_rect(Rect2(1, 10, 5, 3), shoes)

	# Pequeno detalhe muda de lado conforme a direção para facilitar leitura visual.
	if absf(facing_direction.x) > absf(facing_direction.y):
		var side: float = 1.0 if facing_direction.x > 0.0 else -1.0
		draw_rect(Rect2(side * 4.0 - 1.0, -8, 2, 2), Color("26333d"))
	else:
		draw_rect(Rect2(-1, -8, 2, 2), Color("26333d"))
