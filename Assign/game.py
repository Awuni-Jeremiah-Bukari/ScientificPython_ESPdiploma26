from pathlib import Path

import matplotlib.animation as animation
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import ListedColormap


GREEN = ListedColormap(["#E0E0E0", "green"])


class GoL:
    def __init__(self, filename):
        data_path = Path(filename)
        if not data_path.is_absolute():
            data_path = Path(__file__).resolve().parent.parent / data_path

        self.field = np.loadtxt(data_path).T
        self.new_field = np.zeros_like(self.field)
        self.N, self.M = self.field.shape
        self.generation = 0

    def show(self, filename=None, block=True):
        fig, ax = plt.subplots(figsize=(8, 5))
        ax.imshow(self.field, cmap=GREEN, origin="upper")
        ax.set_title(f"generation {self.generation}")
        ax.set_xlabel("Column")
        ax.set_ylabel("Row")

        if filename:
            output_path = Path(filename)
            fig.savefig(output_path, dpi=150, bbox_inches="tight")

        plt.show(block=block)
        return fig, ax

    def check_life(self, value, nsum):
        if value == 1:
            return 1 if nsum in (2, 3) else 0
        return 1 if nsum == 3 else 0

    def evolve(self):
        self.new_field.fill(0)

        for i in range(1, self.N - 1):
            for j in range(1, self.M - 1):
                neighbour_sum = (
                    np.sum(self.field[i - 1:i + 2, j - 1:j + 2])
                    - self.field[i, j]
                )
                self.new_field[i, j] = self.check_life(
                    self.field[i, j], neighbour_sum
                )

        self.field, self.new_field = self.new_field, self.field
        self.generation += 1

    def run(self, nsteps):
        for _ in range(nsteps):
            self.evolve()

    def animate(self, nsteps, interval=200, block=True):
        fig, ax = plt.subplots(figsize=(8, 5))
        image = ax.imshow(
            self.field,
            cmap=GREEN,
            origin="upper",
            animated=True,
        )
        ax.set_xlabel("Column")
        ax.set_ylabel("Row")
        ax.set_title(f"generation {self.generation}")

        def update(frame):
            if frame > 0:
                self.evolve()
            image.set_data(self.field)
            ax.set_title(f"generation {self.generation}")
            return (image,)

        anim = animation.FuncAnimation(
            fig,
            update,
            frames=nsteps + 1,
            interval=interval,
            blit=True,
            repeat=False,
        )
        plt.show(block=block)
        return anim

    def save_gif(self, filename, nsteps, fps=5):
        fig, ax = plt.subplots(figsize=(8, 5))
        image = ax.imshow(
            self.field,
            cmap=GREEN,
            origin="upper",
            animated=True,
        )
        ax.set_xlabel("Column")
        ax.set_ylabel("Row")
        ax.set_title(f"generation {self.generation}")

        def update(frame):
            if frame > 0:
                self.evolve()
            image.set_data(self.field)
            ax.set_title(f"generation {self.generation}")
            return (image,)

        anim = animation.FuncAnimation(
            fig,
            update,
            frames=nsteps + 1,
            interval=1000 / fps,
            blit=True,
            repeat=False,
        )
        output_path = Path(filename)
        anim.save(output_path, writer=animation.PillowWriter(fps=fps))
        plt.close(fig)
        return output_path


if __name__ == "__main__":
    game = GoL("data/ships.txt")
    print(f"Field shape: {game.N} x {game.M}")

    game.show(block=False)
    game.run(30)
    game.show(filename="gameoflife-generation-20.png", block=False)
    game.animate(nsteps=20, interval=200)
