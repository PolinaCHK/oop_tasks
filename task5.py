
class Audio:
    def __init__(self, title, duration):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Название не может быть пустым")

        if not isinstance(duration, int) or isinstance(duration, bool) or duration <= 0:
            raise ValueError("Длительность должна быть положительным целым числом")

        self.title = title
        self.duration = duration

    def description(self):
        return f"{self.title}, {self.duration} сек."


class Song(Audio):
    def __init__(self, title, duration, artist):
        super().__init__(title, duration)

        if not isinstance(artist, str) or not artist.strip():
            raise ValueError("Исполнитель не может быть пустым")

        self.artist = artist

    def description(self):
        return f"Песня: {self.title}, исполнитель: {self.artist}, {self.duration} сек."


class Podcast(Audio):
    def __init__(self, title, duration, host):
        super().__init__(title, duration)

        if not isinstance(host, str) or not host.strip():
            raise ValueError("Ведущий не может быть пустым")

        self.host = host

    def description(self):
        return f"Подкаст: {self.title}, ведущий: {self.host}, {self.duration} сек."


class Player:
    def __init__(self):
        self.records = []
        self.current_index = 0
        self._volume = 50

    @property
    def volume(self):
        return self._volume

    @volume.setter
    def volume(self, value):
        if not isinstance(value, int) or isinstance(value, bool) or value < 0 or value > 100:
            raise ValueError("Громкость должна быть от 0 до 100")

        self._volume = value

    def add_record(self, record):
        self.records.append(record)

    def total_duration(self):
        total = 0

        for record in self.records:
            total += record.duration

        return total

    def play_next(self):
        if self.current_index >= len(self.records):
            return None

        record = self.records[self.current_index]
        self.current_index += 1

        return record.description()
