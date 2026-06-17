# EJERCICIO 9 - JUEGO: BATALLA POKEMON
import random, time

class Pokemon:
    def __init__(self, nombre, hp, ataque, defensa, tipo):
        self.nombre = nombre
        self.hp = hp
        self.hp_max = hp  # guardar HP máximo
        self.ataque = ataque
        self.defensa = defensa
        self.tipo = tipo

    @property
    def vivo(self):
        return self.hp > 0

    def barra_vida(self):
        pct = self.hp / self.hp_max
        lleno = int(pct * 20)
        return f"{'█' * lleno}{'░' * (20 - lleno)} {self.hp}/{self.hp_max}"
    
    def atacar(self, objetivo):
        crit = random.random() < 0.15           # 15% golpe critico
        poder = self.ataque * (random.uniform(0.8, 1.2)) 
        daño = max(1, int(poder - objetivo.defensa * 0.5))
        if crit:
            daño = int(daño * 1.5)
        objetivo.hp = max(0, objetivo.hp - daño)
        return daño, crit

#--- POKEMON DISPONIBLES ---
POKEMONES = [
    Pokemon("Pikachu", 100, 55, 40, "Eléctrico"),
    Pokemon("Charmander", 110, 52, 43, "Fuego"),
    Pokemon("Squirtle", 120, 48, 65, "Agua"),
    Pokemon("Bulbasaur", 115, 49, 49, "Planta"),
    Pokemon("Eevee", 105, 55, 50, "Normal")
]

print("=" * 45)
print("          BATALLA POKÉMON EN PYTHON ")
print("=" * 45)

for i, p in enumerate(POKEMONES):
    print(f" {i+1}) [{p.nombre:12}] HP:{p.hp_max:3} | ATK:{p.ataque} | DEF:{p.defensa} | Tipo:{p.tipo}")

jugador = POKEMONES[int(input("\n Elige tu Pokemon (1-5): ")) - 1]
rival = random.choice([p for p in POKEMONES if p != jugador])
print(f"\n {jugador.nombre} vs {rival.nombre} - ¡QUE EMPIECE!")
time.sleep(1)

ronda = 0
while jugador.vivo and rival.vivo:
    ronda += 1
    print(f"\n\n--- Ronda {ronda} ---")
    print(f"{jugador.nombre}: {jugador.barra_vida()}")
    print(f"{rival.nombre}:   {rival.barra_vida()}")
    input("Presiona Enter para atacar...")
    
    d1, c1 = jugador.atacar(rival)
    crit1 = " ¡CRITICO!" if c1 else ""
    print(f" {jugador.nombre} hace {d1} daño!{crit1}")
    
    if rival.vivo:
        d2, c2 = rival.atacar(jugador)
        crit2 = " ¡CRITICO!" if c2 else ""
        print(f" {rival.nombre} hace {d2} daño!{crit2}")

ganador = jugador.nombre if jugador.vivo else rival.nombre
print(f"\n ¡{ganador} GANA LA BATALLA!")