
from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()

window.title = "FOREST SURVIVAL"

Sky()

# Ground
ground = Entity(
    model="plane",
    scale=100,
    texture="grass",
    texture_scale=(50,50),
    collider="box"
)

# Player
player = FirstPersonController()
player.position = (0,2,0)
player.speed = 5

# Trees
for i in range(40):
    x = random.randint(-30,30)
    z = random.randint(-30,30)

    trunk = Entity(
        model="cylinder",
        color=color.rgb(95,60,30),
        scale=(0.7,5,0.7),
        position=(x,2.5,z),
        collider="box"
    )

    leaves = Entity(
        model="sphere",
        color=color.rgb(25,100,35),
        scale=4,
        position=(x,5,z)
    )

# Lighting
sun = DirectionalLight()
sun.look_at(Vec3(1,-1,-1))

app.run()

