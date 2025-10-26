from types import SimpleNamespace

class Object3D:
    def __init__(self):
        self.children = []

    def add(self, obj):
        self.children.append(obj)

class Cube:
    def __init__(self, game):
        self.geometry = {
            "pieceCornerRadius": 0.12,
            "edgeCornerRoundness": 0.15,
            "edgeScale": 0.82,
            "edgeDepth": 0.01
        }

        self.holder = Object3D()
        self.object = Object3D()
        self.animator = Object3D()

        self.holder.add(self.animator)
        self.animator.add(self.object)

        game.world.scene.add(self.holder)

# Example dummy setup to simulate the structure
class Scene(Object3D):
    pass

class World:
    def __init__(self):
        self.scene = Scene()

class Game:
    def __init__(self):
        self.world = World()

# Example usage
game = Game()
cube = Cube(game)
