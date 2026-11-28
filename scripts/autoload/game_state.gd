extends Node

signal coins_changed(new_total: int)
signal clue_discovered(clue_id: String)
signal affinity_changed(character_id: String, new_value: int)

const STARTING_COINS: int = 12

var coins: int = STARTING_COINS
var day_number: int = 1
var minutes_of_day: int = 7 * 60
var general_reputation: int = 0
var discovered_clues: Array[String] = []
var inventory: Array[Dictionary] = []
var npc_affinity: Dictionary = {}


func start_new_game() -> void:
	coins = STARTING_COINS
	day_number = 1
	minutes_of_day = 7 * 60
	general_reputation = 0
	discovered_clues.clear()
	inventory.clear()
	npc_affinity.clear()
	coins_changed.emit(coins)


func add_coins(amount: int) -> void:
	if amount == 0:
		return
	coins = maxi(0, coins + amount)
	coins_changed.emit(coins)


func has_clue(clue_id: String) -> bool:
	return discovered_clues.has(clue_id)


func discover_clue(clue_id: String) -> bool:
	if clue_id.is_empty() or discovered_clues.has(clue_id):
		return false
	discovered_clues.append(clue_id)
	clue_discovered.emit(clue_id)
	return true


func get_affinity(character_id: String) -> int:
	return int(npc_affinity.get(character_id, 0))


func change_affinity(character_id: String, amount: int) -> int:
	if character_id.is_empty():
		return 0
	var updated_value: int = clampi(get_affinity(character_id) + amount, -100, 100)
	npc_affinity[character_id] = updated_value
	affinity_changed.emit(character_id, updated_value)
	return updated_value
