class_name Interactable
extends Node2D

var object_id: String = "prototype_object"
var display_name: String = "Objeto de teste"
var description: String = "Conteúdo provisório para testar a interação."
var interaction_kind: String = "inspect"
var accent_color: Color = Color("d5a85d")


func configure(
	new_id: String,
	new_title: String,
	new_description: String,
	new_kind: String,
	new_color: Color
) -> void:
	object_id = new_id
	display_name = new_title
	description = new_description
	interaction_kind = new_kind
	accent_color = new_color
	queue_redraw()


func _ready() -> void:
	add_to_group("interactables")


func _draw() -> void:
	if interaction_kind == "npc":
		_draw_test_npc()
	else:
		_draw_test_object()


func _draw_test_npc() -> void:
	draw_rect(Rect2(-10, 1, 20, 15), Color(0.0, 0.0, 0.0, 0.18))
	draw_rect(Rect2(-6, -13, 12, 12), Color("49362d"))
	draw_rect(Rect2(-5, -11, 10, 9), Color("d7a982"))
	draw_rect(Rect2(-7, 0, 14, 15), accent_color)
	draw_rect(Rect2(-8, 13, 6, 4), Color("29323c"))
	draw_rect(Rect2(2, 13, 6, 4), Color("29323c"))


func _draw_test_object() -> void:
	draw_rect(Rect2(-9, -7, 18, 15), Color(0.0, 0.0, 0.0, 0.2))
	draw_rect(Rect2(-8, -10, 16, 16), accent_color)
	draw_rect(Rect2(-5, -7, 10, 2), Color("fff1ce"))
	draw_rect(Rect2(-5, -2, 10, 2), Color("7f6950"))
	draw_rect(Rect2(-5, 3, 7, 2), Color("7f6950"))
