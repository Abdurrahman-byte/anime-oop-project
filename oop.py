class Anime:
    def __init__(self, title, episodes):
        self.title = title
        self.episodes = episodes

    def show_info(self):
        print(f"Title: {self.title}")
        print(f"Episodes: {self.episodes}")

    def add_episodes(self):
        self.episodes += 1

anime = Anime("Naruto", 220)

anime.add_episodes()

anime.show_info()

print(anime.episodes)