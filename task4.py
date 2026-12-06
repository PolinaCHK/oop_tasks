class Book:
	def __init__(self, inventory_id, title):
		self.inventory_id = inventory_id
		self.title = title


class Reader:
	def __init__(self, reader_id, name):
		self.name = name
		self.reader_id = reader_id
		self.taken_books = []

	def contains(self, book): # True — книга есть у читателя False — книги у читателя нет
		return book in self.taken_books
	

class Library:
	def __init__(self):
		self.reg_books = []
		self.reg_readers = []


	def add_book(self, book):
		for existing_book in self.reg_books:
			if existing_book.inventory_id == book.inventory_id:
				raise ValueError("Книга с таким ID уже зарегистрирована ")
		self.reg_books.append(book)


	def register_reader(self, reader):
		for existing_reader in self.reg_readers:
			if existing_reader.reader_id == reader.reader_id:
				raise ValueError("Читатель с таким ID уже зарегистрирован ")
		self.reg_readers.append(reader)


	def lend_book(self, inventory_id, reader_id):
		book = None
		reader = None

		for b in self.reg_books:
			if b.inventory_id == inventory_id:
				book = b
				break

		for r in self.reg_readers:
			if r.reader_id == reader_id:
				reader = r
				break

		if book is None:
			raise ValueError("Книга не найдена ")

		if reader is None:
			raise ValueError("Читатель не зарегистрирован ")

		for r in self.reg_readers:
			if r.contains(book):
				raise ValueError("Эта книга выдана другому читателю, Вы не можете ее взять")

		reader.taken_books.append(book)



	def return_book(self, inventory_id, reader_id):
		book = None
		reader = None

		for b in self.reg_books:
			if b.inventory_id == inventory_id:
				book = b
				break

		for r in self.reg_readers:
			if r.reader_id == reader_id:
				reader = r
				break

		if book is None:
			raise ValueError("Книга не найдена ")

		if reader is None:
			raise ValueError("Читатель не зарегистрирован ")

		if not reader.contains(book):
			raise ValueError("Эта книга Вам не выдана")

		reader.taken_books.remove(book)



	def available_books(self):
		result = []
		for book in self.reg_books:
			is_taken = False

			for reader in self.reg_readers:
				if reader.contains(book):
					is_taken = True
					break
			if is_taken == False:
				result.append(book)
		return result