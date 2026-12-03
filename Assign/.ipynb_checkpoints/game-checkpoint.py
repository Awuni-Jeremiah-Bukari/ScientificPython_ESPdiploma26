from pathlib import Path
import time
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.colors import ListedColormap

GREEN = ListedColormap(["#E0E0E0", "green"]) # you can change the color to whatever you like

class GoL:

    def __init__(self, filename):
        self.field = np.loadtxt(Path(__file__).parent.parent / "data" / "ships.txt").T # read the file with numpy and transpose (cause of the way I created the file)
        self.new_field = np.zeros_like(self.field) # put zeros there - this is a second array, for the next generation
        self.N, self.M = self.field.shape # get them from the shape of what you read, they are dimensions
        self.generation = 0

    

    def show(self):
        plt.imshow(self.field, cmap=GREEN)
        plt.title(f"generation {self.generation}")
        plt.show() #or save


    def check_life(self, value, nsum):
        #put all the ifs here 
      def evolve(self):
        # here you need to get the new "generation"
        # two loops over the rows `i` and columns `j` of the **interior** of the field
        # For every cell add up its 8 neighbours
        # write the result of check_life into new_field
        # swap the fields
        #increase "generation"
       def run(self, nsteps):
        #call evolve nsteps times

        game = GoL("data/ships.txt") #make sure you have the right path
       print(game.N, game.M)   # should be 40 64 
       game.show() 
#game = GoL("data/ships.txt")
#game.run(30)
#game.show()  


import matplotlib.animation as animation          # at the top of the file

def save_gif(self, filename, nsteps, fps=5):
        fig, ax = plt.subplots()
        image = ax.imshow(self.field, cmap=GREEN) #change the color if you wish

        def update(frame):                        # FuncAnimation calls this with frame = 0, 1, 2, ...
            if frame > 0:                         # frame 0 is the picture we already have
                self.evolve()
            image.set_data(self.field)            # replace the numbers behind the picture
            ax.set_title(f"generation {self.generation}")
            return [image]

        anim = animation.FuncAnimation(fig, update, frames=nsteps + 1, interval=1000 / fps)
        anim.save(filename, writer=animation.PillowWriter(fps=fps))
        plt.close(fig)




#```python
#nsum[1:-1, 1:-1] = #fill the 8 "shifted" fields here
#```

game = GoL("data/ships.txt")

print(game.N, game.M)

game.show()





