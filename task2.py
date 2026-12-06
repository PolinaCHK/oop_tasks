

class Animal:
	def __init__(self, name, age):
		
		errors = []

		if not isinstance(age,int):
			errors.append("Возраст должен быть целым числом")
		
		elif age < 0:
			errors.append("Возраст должен быть неотрицательным")
		
		if not isinstance(name,str):
			errors.append("Имя животного должно быть строкой")

		else:
			if len(name) == 0:
				errors.append("У животного должно быть имя")
			else:
				if not name.isalpha():
					errors.append("Имя должно содержать только буквы")
				
				if not name[0].isupper():
					errors.append("Первая буква должна быть заглавной")
				
				if not name[1:].islower():
					errors.append("Остальные буквы должны быть строчными")

		if len(errors) != 0 :
			raise ValueError(". ".join(errors))

		self.name = name
		self.age = age 


	def speak(self):
		return "Звук животного"


class Cat(Animal):
	def __init__(self, name, age, color):
		super().__init__(name, age)
		self.color = color

	def speak(self):
		return "Мяу"

class Dog(Animal):
	def __init__(self, name, age, breed):
		super().__init__(name, age)
		self.breed = breed

	def speak(self):
		return "Гав"

class Zoo:
	def __init__(self):
		self.animals = []


	def add_animal(self, animal):
		self.animals.append(animal)

	def voices(self):
		voice = []
		for animal in self.animals:
			voice.append(animal.speak())
		return voice


