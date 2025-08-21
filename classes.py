# Base Character class
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health
        self.block_next = False


    def attack(self, opponent):
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
        if opponent.block_next:
            print(f"{opponent.name} blocks the attack!")
            opponent.block_next = False
        else:
            opponent.health -= self.attack_power
            print(f"{self.name} attacks {opponent.name} for {self.attack_power} damage!")

    def heal(self):
        heal_amount = 20
        self.health = min(self.max_health, self.health + heal_amount)
        print(f"{self.name} heals for {heal_amount}. Health: {self.health}/{self.max_health}")


    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)
    
    def special_ability(self, opponent):
        print(f"{self.name} uses 'Power Slam'!")
        opponent.health -= self.attack_power + 10

    def defensive_ability(self):
        self.block_next = True
        print(f"{self.name} prepare for impact!")

# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)
    
    def special_ability(self, opponent):
        print(f"{self.name} casts 'Fireball'!")
        opponent.health -= self.attack_power + 15

    def defensive_ability(self):
        self.block_next = True
        print(f"{self.name} summon a magic barrier!")

# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)

    def regenerate(self):
        self.health += 5
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")

    def attack(self, opponent):
        damage = self.attack_power +5
        if opponent.block_next:
            print(f"{opponent.name} blocks the wizard’s attack!")
            opponent.block_next = False
        else:
            opponent.health -= damage
            print(f"{self.name} casts a spell for {damage} damage!")

# Create Archer class
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=115, attack_power=30)
    
    def special_ability(self, opponent):
        print(f"{self.name} uses 'Quick Shot'!")
        for _ in range(2):
            opponent.health -= self.attack_power +12

    def defensive_ability(self):
        self.block_next = True
        print(f"{self.name} prepares to evade!")

# Create Paladin class 
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=130, attack_power=33)

    def special_ability(self, opponent):
        print(f"{self.name} uses 'Holy Strike'!")
        opponent.health -= self.attack_power + 14

    def defensive_ability(self):
        self.block_next = True
        print(f"{self.name} activates 'Divine Shield'!")



    

