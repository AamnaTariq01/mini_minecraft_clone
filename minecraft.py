from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController

app = Ursina()

block_types = [
    {'name': 'Grass', 'texture': 'grass.png', 'color': color.white},
    {'name': 'Stone', 'texture': 'white_cube', 'color': color.gray},
    {'name': 'Sand',  'texture': 'white_cube', 'color': color.yellow},
]

selected_block = 0

player = FirstPersonController()
Sky()
DirectionalLight(y=2, z=3, shadows=True)
AmbientLight(color=color.rgba(200, 200, 200, 0.5))

jump_sound = Audio('jump.wav', autoplay=False)
prev_is_jumping = False  # <-- NEW

boxes = []
for i in range(20):
    for j in range(20):
        box = Button(
            color=block_types[0]['color'],
            model='cube',
            position=(j, 0, i),
            texture=block_types[0]['texture'],
            parent=scene,
            origin_y=0.5
        )
        boxes.append(box)

block_text = Text(f'Block: {block_types[selected_block]["name"]}', position=(-0.7, 0.45), scale=2, color=color.azure, background=True)

def update_block_text():
    block_text.text = f'Block: {block_types[selected_block]["name"]}'

def update():
    global prev_is_jumping
    if player.grounded and held_keys['space']:
        if not prev_is_jumping:
            jump_sound.play()
            prev_is_jumping = True
    elif not held_keys['space']:
        prev_is_jumping = False

def input(key):
    global selected_block
    if key == 'q':
        application.quit()
    if key == '1':
        selected_block = 0
        update_block_text()
    if key == '2':
        selected_block = 1
        update_block_text()
    if key == '3':
        selected_block = 2
        update_block_text()
    for box in boxes:
        if box.hovered:
            if key == 'left mouse down':
                new = Button(
                    color=block_types[selected_block]['color'],
                    model='cube',
                    position=box.position + mouse.normal,
                    texture=block_types[selected_block]['texture'],
                    parent=scene,
                    origin_y=0.5
                )
                boxes.append(new)
            if key == 'right mouse down':
                boxes.remove(box)
                destroy(box)

app.run()
