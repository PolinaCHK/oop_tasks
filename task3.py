class Item:
	def __init__(self, item_id, name, weight):
		if weight <= 0:
			raise ValueError("Вес должен быть положительным ")
		self.item_id = item_id
		self.name = name
		self.weight = weight

class Inventory:
	def __init__(self, capacity):
		if capacity <= 0:
			raise ValueError("Вместимость должна быть положительной ")
		self._capacity = capacity
		self.items = []

	@property
	def capacity(self):
		return self._capacity

	@property # чтобы писать total_weight а не total_weight()
	def total_weight(self):
		total = 0
		for item in  self.items:
			total += item.weight
		return total

	def add(self, item):
		for _ in self.items:
			if item.item_id == _.item_id:
				raise ValueError("Предмет с таким ID уже существует ")
		if self._capacity >= self.total_weight + item.weight:
			self.items.append(item)
		else: 
			raise ValueError("Превышение веса")


	def remove(self, item_id):
		for existing_item in self.items:
			if existing_item.item_id == item_id:
				self.items.remove(existing_item)
				return existing_item
		raise ValueError("Предмета с таким ID нет")


class Hero:
	def __init__(self, name, capacity):
		self.name = name
		self.inventory = Inventory(capacity)


	def pick_up(self,item):
		return self.inventory.add(item)

	def drop(self,item_id):
		return self.inventory.remove(item_id)

		