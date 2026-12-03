import math
import random
import arcade
import ShipFunctions
import AsteroidFunctions
import Globals

class Bullet:
    def __init__(self, X, Y, Angle):
        self.X = X + math.cos(Angle) * 20
        self.Y = Y + math.sin(Angle) * 20
        self.Speed = 10

        self.Angle = Angle

        self.Lasted = 0
        self.LifeSpan = 60

class Ship:
    def __init__(self):
        self.X = 512
        self.Y = 382
        self.MoveSpeed = 0

        self.Angle = 0
        self.TurnSpeed = 0

        self.DirectionRadians = 0

class Upgrade:
    def __init__(self, Name, Description, Cost, X, Y, ConnectedTo, UpgradeFunction, UpgradeCount):
        self.Name = Name
        self.Description = Description
        self.Cost = Cost
        self.X = X
        self.Y = Y
        self.ConnectedTo = ConnectedTo
        self.UpgradeFunction = UpgradeFunction
        self.UpgradeCount = UpgradeCount

    def on_pre_draw(self):
        if self.ConnectedTo != -1:
            arcade.draw_line(self.X, self.Y, Globals.AllUpgrades[self.ConnectedTo]["X"], Globals.AllUpgrades[self.ConnectedTo]["Y"], arcade.color.WHITE, 4)
    def on_draw(self):
        if self.UpgradeCount > 0:
            arcade.draw_lrbt_rectangle_filled(self.X - 20, self.X + 20, self.Y - 20, self.Y + 20, arcade.color.GRAY)
            arcade.draw_text(str(self.Cost), self.X, self.Y, arcade.color.WHITE, 40 / len(str(self.Cost)), anchor_x="center", anchor_y="center")
        else:
            arcade.draw_lrbt_rectangle_filled(self.X - 20, self.X + 20, self.Y - 20, self.Y + 20, arcade.color.DARK_GRAY)
            arcade.draw_text("MAX", self.X, self.Y, arcade.color.WHITE, 40 / len("MAX"), anchor_x="center", anchor_y="center")

class UpgradeScreen(arcade.View):
    def __init__(self):
        super().__init__()
        arcade.set_background_color(arcade.color.BLACK)
        self.MouseX = 0
        self.MouseY = 0

        self.Upgrades = {}
        for UpgradeName, UpgradeData in Globals.AllUpgrades.items():
            self.Upgrades[UpgradeName] = Upgrade(UpgradeData["Name"], UpgradeData["Description"], UpgradeData["Cost"], UpgradeData["X"], UpgradeData["Y"], UpgradeData["ConnectedTo"], UpgradeData["UpgradeFunction"], UpgradeData["UpgradeCount"])

    def on_mouse_press(self, X, Y, Button, Modifiers):
        if 1014 - 200 <= X <= 1014:
            if 10 <= Y <= 60:
                Globals.Screen = "Game"
                Globals.RunTime = 0
                self.window.show_view(GameScreen())
        for Upgrade in self.Upgrades:
            if self.Upgrades[Upgrade].UpgradeCount > 0:
                if -20 <= self.Upgrades[Upgrade].X - self.MouseX <= 20:
                    if -20 <= self.Upgrades[Upgrade].Y - self.MouseY <= 20:
                        if Globals.Points >= self.Upgrades[Upgrade].Cost:
                            Globals.Points -= self.Upgrades[Upgrade].Cost
                            self.Upgrades[Upgrade].Cost = int(self.Upgrades[Upgrade].Cost * 2)
                            self.Upgrades[Upgrade].UpgradeCount -= 1
                            Globals.AllUpgrades[self.Upgrades[Upgrade].Name]["Cost"] = self.Upgrades[Upgrade].Cost
                            Globals.AllUpgrades[self.Upgrades[Upgrade].Name]["UpgradeCount"] = self.Upgrades[Upgrade].UpgradeCount
                            self.Upgrades[Upgrade].UpgradeFunction()

    def on_mouse_motion(self, X, Y, DX, DY):
        self.MouseX = X
        self.MouseY = Y

    def on_draw(self):
        self.clear()

        arcade.draw_text("Current points: " + str(Globals.Points), 10, 10, arcade.color.WHITE, 20)

        arcade.draw_line(1014 - 200, 60, 1014, 60, arcade.color.WHITE, 4)
        arcade.draw_line(1014, 60, 1014, 10, arcade.color.WHITE, 4)
        arcade.draw_line(1014, 10, 1014 - 200, 10, arcade.color.WHITE, 4)
        arcade.draw_line(1014 - 200, 10, 1014 - 200, 60, arcade.color.WHITE, 4)
        arcade.draw_text("Play", 1014 - 100, 35, arcade.color.WHITE, 20, anchor_x="center", anchor_y="center")

        for Upgrade in self.Upgrades:
            self.Upgrades[Upgrade].on_pre_draw()
        for Upgrade in self.Upgrades:
            self.Upgrades[Upgrade].on_draw()

            if -20 <= self.Upgrades[Upgrade].X - self.MouseX <= 20:
                if -20 <= self.Upgrades[Upgrade].Y - self.MouseY <= 20:
                    arcade.draw_text(self.Upgrades[Upgrade].Name, self.MouseX, self.MouseY - 30, arcade.color.WHITE, 20, anchor_x="center", anchor_y="center")
                    arcade.draw_text(self.Upgrades[Upgrade].Description, self.MouseX, self.MouseY - 50, arcade.color.WHITE, 20, anchor_x="center", anchor_y="center")

class GameScreen(arcade.View):
    def __init__(self):
        super().__init__()
        arcade.set_background_color(arcade.color.BLACK)
        self.KeysPressed = []
        self.Ship = Ship()
        self.Bullets = []
        self.Asteroids = []

    def on_key_press(self, Key, Modifiers):
        if Key not in self.KeysPressed:
            self.KeysPressed.append(Key)
        if arcade.key.Z in self.KeysPressed:
            self.Bullets.append(Bullet(self.Ship.X, self.Ship.Y, self.Ship.DirectionRadians))

    def on_key_release(self, Key, Modifiers):
        if Key in self.KeysPressed:
            self.KeysPressed.remove(Key)

    def on_update(self, DeltaTime):
        ShipFunctions.Move(self.Ship, self.KeysPressed)
        ShipFunctions.MoveBullets(self.Bullets)

        if len(self.Asteroids) < 10:
            if Globals.UFOsEnabled and random.randint(1, 10) == 1:
                self.Asteroids.append(AsteroidFunctions.CreateAsteroid(0, 2))
            else:
                self.Asteroids.append(AsteroidFunctions.CreateAsteroid(0, 1))

        ShipFunctions.GetHit(self, self.Ship, self.Asteroids)

        AsteroidFunctions.Move(self.Asteroids, self.Bullets)

        Globals.RunTime += DeltaTime

        if Globals.RunTime >= Globals.MaxRunTime:
            self.window.show_view(UpgradeScreen())

    def on_draw(self):
        self.clear()

        ShipFunctions.Draw(self.Ship, self.Bullets)
        AsteroidFunctions.Draw(self.Asteroids)

        global Points
        arcade.draw_text(f"Points: {Globals.Points}", 10, 10, arcade.color.WHITE, 20)

        arcade.draw_lrbt_rectangle_filled(1014 - 100,1014,10, 20, arcade.color.GRAY)
        arcade.draw_lrbt_rectangle_filled(1014 - 100, 1014 - 100 * (Globals.RunTime / Globals.MaxRunTime), 10, 20, arcade.color.GREEN)

def Main():
    Window = arcade.Window(1024, 764, "Asteroids")
    Window.show_view(UpgradeScreen())
    arcade.run()

if __name__ == "__main__":
    Main()