from abc import ABC, abstractmethod

class Game(ABC):
    @abstractmethod
    def play(self):
        pass


class FlamesGame(Game):
    def __init__(self, name1, name2):

        self._name1 = name1.strip()
        self._name2 = name2.strip()

    def _remove_common_letters(self):
        """Remove common letters and return remaining strings + counts."""
        n1_list = list(self._name1.replace(" ", "").lower())
        n2_list = list(self._name2.replace(" ", "").lower())

        for char in self._name1.lower():
            if char in n2_list:
                n1_list.remove(char)
                n2_list.remove(char)

        return "".join(n1_list), "".join(n2_list), len(n1_list), len(n2_list)

    def _flames_result(self, count):
        """Apply FLAMES elimination process."""
        flames = ["Friendship", "Love", "Affection", "Marriage", "Enemy", "Sibling"]
        idx = 0
        while len(flames) > 1:
            idx = (idx + count - 1) % len(flames)
            flames.pop(idx)
        return flames[0]


    def play(self):
        rem1, rem2, c1, c2 = self._remove_common_letters()
        total = c1 + c2

        print(f"Your name                : {self._name1}")
        print(f"Crush name               : {self._name2}")
        print(f"Your name remaining      : {rem1}")
        print(f"Crush name remaining     : {rem2}")
        print(f"Count remaining [your name] : {c1}")
        print(f"Count remaining [crush]     : {c2}")
        print(f"Sum                         : {total}")

        if total == 0:
            print("Relationship               : Not Compatible")
        else:
            relation = self._flames_result(total)
            print(f"Relationship               : {relation}")


if __name__ == "__main__":
    name1 = input("Enter your name: ")
    name2 = input("Enter your crush's name: ")

    game = FlamesGame(name1, name2)
    game.play()
