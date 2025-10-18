from mapmanager import MapManager
from direct.showbase.ShowBase import ShowBase
class Game(ShowBase):
    def __init__(self):
        ShowBase.__init__(self)
        self.maps = MapManager()

game = Game()
game.maps.addblock((0, 0, 0))
game.maps.addblock((1, 0, 0))
game.maps.addblock((-1, 0, 0))
game.maps.addblock((0, 1, 0))
game.maps.addblock((0, -1, 0))
game.maps.addblock((0, 0, 1))
game.maps.addblock((0, 0, -1))
game.run()