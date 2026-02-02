import random

print("Игра : просто город где все зачем то дерутсья")
print("смысл игры просто драться чтобы просто драться а другого смысла я не придумал")
class Def:
    def __init__(self):
        self.timedefense = 0
        self.name = ""
        self.health = 0
        self.attack_val = 0
        self.defense = 0

    def attack(self, target):
        damage = self.attack_val - target.defense - target.timedefense
        if damage < 0: damage = 0
        print(f" {self.name} атакует {target.name} и наносит {damage} урона")
        target.health -= damage

    def status(self):
        print(f" {self.name}: {self.health} здоровья; {self.defense} защиты; {self.attack_val} атаки")

    def is_alive(self):
        return self.health > 0


class Barbarian(Def):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.attack_val = 20 * a
        self.defense = 0 * a
        self.health = 120 * a


class Quard(Def):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.attack_val = 10 * a
        self.defense = 15 * a
        self.health = 150 * a

    def quard(self, target):
        print(f"{self.name} защищает {target.name} и увеличивает его защиту на 15")
        target.timedefense += 15


class Lifestealer(Def):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.attack_val = 14 * a
        self.defense = 5 * a
        self.health = 90 * a

    def attack(self, target):
        damage = self.attack_val - target.defense - target.timedefense
        if damage < 0: damage = 0
        lifesteal = damage * 0.5
        print(f" {self.name} атакует {target.name} и наносит {damage} урона")
        print(f"{self.name} восстанавливает {lifesteal} ОЗ")
        self.health += lifesteal
        target.health -= damage


class Mage(Def):
    def __init__(self, name):
        super().__init__()
        self.name = name
        self.health = 40 * a
        self.defense = 0 * a
        self.attack_val = 30 * a

    def regeneration(self, target):
        print(f" {self.name} исцеляет {target.name} на 24 ОЗ")
        target.health += 24


def show_game_world(heroes, enemies):
    print("\n" + "=" * 30)
    print("ТЕКУЩЕЕ СОСТОЯНИЕ БОЯ")
    print("--- Ваши герои ---")
    for h in heroes:
        status = "ЖИВ" if h.is_alive() else "МЕРТВ"
        print(f"[{status}] {h.name}: HP {h.health:.1f}")
    print("--- Враги ---")
    for e in enemies:
        status = "ЖИВ" if e.is_alive() else "МЕРТВ"
        print(f"[{status}] {e.name}: HP {e.health:.1f}")
    print("=" * 30 + "\n")


a = 1
characters = []
print("Создайте 3 персонажей для вашей команды")
for i in range(3):
    print(f"--- Персонаж №{i + 1} ---")
    name = input("Введите имя: ")
    print("Выберите класс:\n1 - Варвар\n2 - Страж\n3 - Вампир\n4 - Маг")
    b = int(input("Выбор: "))
    if b == 1:
        characters.append(Barbarian(name))
    elif b == 2:
        characters.append(Quard(name))
    elif b == 3:
        characters.append(Lifestealer(name))
    elif b == 4:
        characters.append(Mage(name))

print("Выберите сложность: 1 - Легко, 2 - Средне, 3 - Сложно")
a = int(input()) * 0.6

Enemies = [Barbarian("Злой Варвар"), Lifestealer("Злой Вампир"), Mage("Злой Маг")]
r = 1

while any(c.is_alive() for c in characters) and any(e.is_alive() for e in Enemies):
    print(f"\nРАУНД {r}")
    show_game_world(characters, Enemies)

    for person in characters + Enemies:
        person.timedefense = 0

    for character in characters:
        if not character.is_alive():
            continue

        character.status()

        if isinstance(character, Mage):
            print("1 - Атака, 2 - Исцеление")
            if int(input()) == 2:
                print("Кого исцелить?")
                for i, ally in enumerate(characters):
                    print(f"{i + 1} - {ally.name}")
                idx = int(input()) - 1
                character.regeneration(characters[idx])
                continue

        if isinstance(character, Quard):
            print("1 - Атака, 2 - Защита")
            if int(input()) == 2:
                print("Кого защитить?")
                for i, ally in enumerate(characters):
                    print(f"{i + 1} - {ally.name}")
                idx = int(input()) - 1
                character.quard(characters[idx])
                continue

        print("Кого атаковать?")
        for i, e in enumerate(Enemies):
            alive_status = "Жив" if e.is_alive() else "Мертв"
            print(f"{i + 1} - {e.name} ({alive_status})")

        choice = int(input()) - 1
        if 0 <= choice < len(Enemies) and Enemies[choice].is_alive():
            character.attack(Enemies[choice])
        else:
            print("Промах! Цель уже мертва или неверный выбор.")

    print("\n--- Ход врагов ---")
    for enemy in Enemies:
        if enemy.is_alive():
            alive_targets = [c for c in characters if c.is_alive()]
            if alive_targets:
                target = random.choice(alive_targets)
                enemy.attack(target)
    r += 1

if any(e.is_alive() for e in Enemies):
    print("\nПОРАЖЕНИЕ")
else:
    print("\nПОБЕДА")