# [Your name] — Game Programming Portfolio, Fall 2026

## Gallery

| Project                      | Week | One line                    | Link |
|------------------------------| --- |-----------------------------| --- |
| Text Adventure               | 2–3 | Wizard tower escape         | https://github.com/Gemstone-dev123/game-programming |
| Hello Arcade (paddle + ball) | 6 | Simple breakout game        | https://github.com/Gemstone-dev123/game-programming |
| Midterm: Dungeon             | 8 | randomly generated rooms    | https://github.com/Gemstone-dev123/game-programming |
| Mini Shooter                 | 10–11 | Simple space shooter        | https://github.com/Gemstone-dev123/game-programming |
| Final: AsteroidRougelike     | 12–13 | Asteroids but with upgrades | https://github.com/Gemstone-dev123/AsteroidsRoguelike |

![Final game screenshot](screenshots/final.png)

## Reflection (500–800 words)

### Then and now (100–150 words)
I started out as a simple coder, and I still am. All this class tried teaching me was that AI is needed to make a game, but I managed to push past that to not use AI a single bit, and that makes me happy that I'm able to make a game, showing that I can be a true game developer. I learned a lot about how to make a game, and I learned that I can do it without AI, which is a big deal for me. I also learned that I can make a game that is fun to play, and that is something that shows that I'm pretty good where I am, as I was able to make a game without ai at all.

### A concept I own (150–200 words)
I made the entire upgrade system.

    "Increase Run Time": {
        "Name": "Increase Run Time",
        "Description": "Increases the game time.",
        "Cost": 100,
        "X": 512,
        "Y": 382,
        "ConnectedTo": -1,
        "UpgradeFunction": lambda: globals().update({"MaxRunTime": MaxRunTime + 10}),
        "UpgradeCount": 3
    },

It uses a name, description of the upgrade, how much it costs, its x and y position, what other upgrade its connected to, if any, what the upgrade does, and how many times it can be upgraded.

### Best and worst Copilot moment (150–250 words)
I hardly used AI unless I was forced to, but I deleted all my AI chats. It hardly got the result I wanted unless I was hyper specific, where it'd probably be faster to have done it myself

### What's next (100–150 words)
I'll build on actually finishing more projects. I'll not use any AI for them.

## Links
- [README](README.md)
- [Vibe Log](vibe_log.md)