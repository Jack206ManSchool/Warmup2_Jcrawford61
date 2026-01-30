import math, sys, random

from direct.showbase.ShowBase import ShowBase

from panda3d.core import AmbientLight

class MyApp(ShowBase):

    def __init__(self):
        ShowBase.__init__(self)

        # Loads player model
        self.fighter = self.loader.loadModel("./Assets/sphere")
        self.fighter.reparentTo(self.render)
        self.fighter.setColorScale(1.0, 0.0, 0.0, 1.0)

        # Sets up camera
        self.disableMouse()
        self.camera.setPos(0.0, 0.0, 250.0)
        self.camera.setHpr(0.0, -90.0, 0.0)

        # Sets up control keys
        # Left
        self.accept('arrow_left', self.negativeX, [1])
        self.accept('arrow_left-up', self.negativeX, [0])
        # Right
        self.accept('arrow_right', self.positiveX, [1])
        self.accept('arrow_right-up', self.positiveX, [0])
        # Up
        self.accept('arrow_up', self.positiveY, [1])
        self.accept('arrow_up-up', self.positiveY, [0])
        # Down
        self.accept('arrow_down', self.negativeY, [1])
        self.accept('arrow_down-up', self.negativeY, [0])
        # Escape
        self.accept('escape', self.quit)

        # Section that generates circle (or in my case Pac-Man)
        self.parent = self.loader.loadModel("./Assets/cube")
        x = 0
        # Circle
        for i in range(88):
            theta = x + 0.53
            self.placeholder2 = self.render.attachNewNode("Placeholder2")
            self.placeholder2.setPos(50.0 * math.cos(theta), 
                                    50.0 * math.sin(theta), 
                                    0.0 * math.tan(theta))
            red = 0.6 * random.random() * 0.4
            green = 0.6 * random.random() * 0.4
            blue = 0.6 * random.random() * 0.4
            self.placeholder2.setColorScale(red, green, blue, 1.0)
            self.parent.instanceTo(self.placeholder2)
            x = x + 0.06

        # Mouth
        x = 0
        for i in range(10):
            increment = x + 5.0 + 1.71

            self.placeholder2 = self.render.attachNewNode("Placeholder2")
            self.placeholder2.setPos(2.0 * increment, 
                                    1.0 * increment, 
                                    0.0 * increment)
            red = 0.6 * random.random() * 0.4
            green = 0.6 * random.random() * 0.4
            blue = 0.6 * random.random() * 0.4
            self.placeholder2.setColorScale(red, green, blue, 1.0)
            self.parent.instanceTo(self.placeholder2)

            self.placeholder2 = self.render.attachNewNode("Placeholder2")
            self.placeholder2.setPos(2.0 * increment, 
                                    -1.0 * increment, 
                                    0.0 * increment)
            red = 0.6 * random.random() * 0.4
            green = 0.6 * random.random() * 0.4
            blue = 0.6 * random.random() * 0.4
            self.placeholder2.setColorScale(red, green, blue, 1.0)
            self.parent.instanceTo(self.placeholder2)

            x = x + 1.71

        # Sets Background to Back
        self.setBackgroundColor(0, 0, 0)

        # Fun Fact: This was a challenge to figure out lol
        tempDarknessFix = AmbientLight("tempDarknessFix")
        tempDarknessFix.setColor((5.0, 5.0, 5.0, 5.0))
        tempDarknessFix2 = self.render.attachNewNode(tempDarknessFix)
        self.render.setLight(tempDarknessFix2)

    # Negative X Movement
    def moveNegativeX(self, task):
        self.fighter.setX(self.fighter, -1)
        return task.cont
    def negativeX(self, keyDown):
        if(keyDown):
            self.taskMgr.add(self.moveNegativeX, "moveNegativeX")
        else:
            self.taskMgr.remove("moveNegativeX")

    # Positive X Movement
    def movePositiveX(self, task):
        self.fighter.setX(self.fighter, 1)
        return task.cont
    def positiveX(self, keyDown):
        if(keyDown):
            self.taskMgr.add(self.movePositiveX, "movePositiveX")
        else:
            self.taskMgr.remove("movePositiveX")

    # Negative Y Movement
    def moveNegativeY(self, task):
        self.fighter.setY(self.fighter, -1)
        return task.cont
    def negativeY(self, keyDown):
        if(keyDown):
            self.taskMgr.add(self.moveNegativeY, "moveNegativeY")
        else:
            self.taskMgr.remove("moveNegativeY")

    # Positive Y Movement
    def movePositiveY(self, task):
        self.fighter.setY(self.fighter, 1)
        return task.cont
    def positiveY(self, keyDown):
        if(keyDown):
            self.taskMgr.add(self.movePositiveY, "movePositiveY")
        else:
            self.taskMgr.remove("movePositiveY")

    # Close on Quit
    def quit(self):
        sys.exit()

# Run App
app = MyApp()
app.run()