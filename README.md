# Snake Game

## Overview
This is a simple Snake game implemented in Python using the Pygame library. The game allows players to control a snake to eat food and grow in length while avoiding collisions with the walls and itself.

## Installation

To install the Snake game, you need to have Python 3 and Pygame installed on your system. You can install Pygame using pip:

```
pip install pygame
```

### RPM Package Installation
If you prefer to install the game using an RPM package, you can build it using the provided `snake-game.spec` file. Run the following command in the directory containing the spec file:

```
rpmbuild -ba snake-game.spec
```

This will create an RPM package that you can install using your package manager.

## Running the Game

After installation, you can run the game using the following command:

```
snake-game
```

## Controls
- Use the arrow keys to control the direction of the snake.
- Eat the food to grow the snake.
- Avoid colliding with the walls or the snake's own body.

## Resources
The game assets, such as images and sounds, are located in the `snake` directory.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.