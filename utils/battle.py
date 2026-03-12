import random

def can_hit(attacker, defender):
    """Determine if an attack hits based on attack roll vs. AC."""
    attack_roll = random.randint(1, 20) + attacker.get_attack_modifier()
    return attack_roll >= defender.ac
