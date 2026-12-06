class ClockTime:
	def __init__(self,hours, minutes):

		if not ClockTime.is_valid(hours, minutes):
			raise ValueError("Некорректное время")
			
		self.hours = hours
		self.minutes = minutes


	@staticmethod
	def is_valid(hours, minutes):

		errors = []
		
		if not isinstance(hours, int):
			errors.append("Часы должны быть целыми числами")
		
		if  isinstance(hours, int) and (hours > 23 or hours < 0):
			errors.append("Значение часа должно быть от 0 до 23")
		
		if not isinstance(minutes, int):
			errors.append("Минуты должны быть целыми числами")
		
		if isinstance(minutes, int) and (minutes < 0 or minutes > 59):
			errors.append("Значение минут должно быть от 0 до 59")
		
		if len(errors) != 0 :
			return False
		
		return True


	def add_minutes(self,amount):

		if amount >= 0  and isinstance(amount, int):

			if self.is_valid(self.hours, self.minutes):

				new_minutes = self. minutes + amount

				self.minutes = new_minutes % 60
				self.hours = (new_minutes // 60 + self.hours) % 24

				return self

			else: 
				raise ValueError("Некорректное значение времени")

		else:
			raise ValueError("Сдвинуть время вперед можно на неотрицательное целое число минут")

	
	def to_string(self): # переименовала бы в __str__(self)
		return  f"{self.hours:02d}:{self.minutes:02d}"
		
