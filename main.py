import random


class Monster:

  def __init__(self, name: str, monster_type: str, max_hp: int, atk: int, defense: int):
    self.name = name
    self.monster_type = monster_type
    self.max_hp = max_hp
    self.hp = max_hp
    self.atk = atk
    self.defense = defense
    self.is_defending = False
    self.heal_uses = 2

  def is_alive(self) -> bool:
    return self.hp > 0

  def calculate_damage(self, target: "Monster") -> int:
    base_damage = max(1, self.atk - target.defense)
    variance = random.randint(-2, 2)
    damage = max(1, base_damage + variance)
    if target.is_defending:
      damage = max(1, damage // 2)
    return damage

  def attack(self, target: "Monster") -> int:
    damage = self.calculate_damage(target)
    target.hp = max(0, target.hp - damage)
    return damage

  def defend(self) -> None:
    self.is_defending = True

  def reset_defense(self) -> None:
    self.is_defending = False

  def heal(self) -> int:
    if self.heal_uses <= 0:
      return 0
    self.heal_uses -= 1
    heal_amount = int(self.max_hp * 0.3)
    old_hp = self.hp
    self.hp = min(self.max_hp, self.hp + heal_amount)
    return self.hp - old_hp


def create_monsters() -> list[Monster]:
  return [
      Monster("Lizardman", "Balanced", max_hp=100, atk=20, defense=10),
      Monster("Dragon", "Power", max_hp=90, atk=26, defense=6),
      Monster("Golem", "Defense", max_hp=120, atk=15, defense=15),
  ]


def select_player_monster(monsters: list[Monster]) -> Monster:
  print("=== Select Your Monster ===")
  for idx, monster in enumerate(monsters, start=1):
    print(
        f"{idx}. {monster.name} ({monster.monster_type}) "
        f"[HP: {monster.max_hp}, ATK: {monster.atk}, DEF: {monster.defense}]"
    )

  while True:
    choice = input("Enter the number of your monster (1-3): ").strip()
    if choice in {"1", "2", "3"}:
      return monsters[int(choice) - 1]
    print("Invalid input. Please enter 1, 2, or 3.")


def display_status(player: Monster, cpu: Monster) -> None:
  print("-" * 45)
  print(f"[Player] {player.name}: {player.hp}/{player.max_hp} HP (Heals left: {player.heal_uses})")
  print(f"[CPU]    {cpu.name}: {cpu.hp}/{cpu.max_hp} HP (Heals left: {cpu.heal_uses})")
  print("-" * 45)


def choose_cpu_action(cpu: Monster) -> str:
  if cpu.hp < cpu.max_hp * 0.5 and cpu.heal_uses > 0 and random.random() < 0.30:
    return "3"
  return "2" if random.random() < 0.25 else "1"


def battle(player: Monster, cpu: Monster) -> None:
  print(f"\nBattle Start! {player.name} (Player) vs. {cpu.name} (CPU)\n")
  turn = 1

  while player.is_alive() and cpu.is_alive():
    print(f"--- Turn {turn} ---")
    display_status(player, cpu)

    # Reset defending status at the start of each turn via Monster method
    player.reset_defense()
    cpu.reset_defense()

    # Player's action choice
    while True:
      action = input(
          f"Choose an action (1: Attack, 2: Defend, 3: Heal [{player.heal_uses} left]): "
      ).strip()
      if action in {"1", "2"}:
        break
      if action == "3":
        if player.heal_uses > 0:
          break
        print("No Heal uses remaining! Please choose Attack or Defend.")
        continue
      print("Invalid input. Please enter 1, 2, or 3.")

    cpu_action = choose_cpu_action(cpu)

    # Set defending states first so defenses apply regardless of turn order
    if action == "2":
      player.defend()
      print(f"{player.name} takes a defensive stance!")
    if cpu_action == "2":
      cpu.defend()
      print(f"{cpu.name} takes a defensive stance!")

    # Player executes Attack or Heal
    if action == "1":
      dmg_to_cpu = player.attack(cpu)
      print(f"{player.name} attacks! {cpu.name} takes {dmg_to_cpu} damage!")
      if not cpu.is_alive():
        break
    elif action == "3":
      recovered = player.heal()
      print(f"{player.name} uses Heal and recovers {recovered} HP!")

    # CPU executes Attack or Heal
    if cpu_action == "1":
      dmg_to_player = cpu.attack(player)
      print(f"{cpu.name} attacks! {player.name} takes {dmg_to_player} damage!")
      if not player.is_alive():
        break
    elif cpu_action == "3":
      recovered = cpu.heal()
      print(f"{cpu.name} uses Heal and recovers {recovered} HP!")

    print()
    turn += 1

  print("\n=== Battle Result ===")
  display_status(player, cpu)
  if player.is_alive():
    print(f"Victory! {player.name} defeated {cpu.name}!")
  else:
    print(f"Defeat! {cpu.name} defeated {player.name}...")


def main() -> None:
  monsters = create_monsters()
  player_monster = select_player_monster(monsters)

  remaining_monsters = [m for m in monsters if m is not player_monster]
  cpu_monster = random.choice(remaining_monsters)

  battle(player_monster, cpu_monster)


if __name__ == "__main__":
  main()