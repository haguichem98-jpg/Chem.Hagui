# 🚀 Star Catcher

A tiny mobile game built while learning Claude Code. It's a **web app**: it runs in the phone's
browser, fills the whole screen, and can be added to your home screen like a normal app. It
also works offline once installed.

## How to play

- Slide your finger **left and right** anywhere on the screen to move the spaceship.
  On a computer, use the mouse or the ← → keys.
- Catch stars for points: yellow = 1, blue = 2, pink = 3, rare white supernova = **10**
- Dodge the asteroids: you have 3 lives, and your phone buzzes when you're hit
- Every 15 seconds you reach a **new level**: the galaxy changes colour, and everything gets faster

## Files

| File | What it does |
|------|--------------|
| `index.html` | The whole game |
| `manifest.json` | Tells the phone the app's name, icon and full-screen mode |
| `sw.js` | Service worker: saves the files so the game works offline |
| `icons/` | The app icon |

## Putting it on your phone

The phone needs to load the game from a web address (https). The easiest way is GitHub Pages:

1. On GitHub, open the repo → **Settings** → **Pages**
2. Under "Branch", pick the branch with the game and the `/ (root)` folder, then **Save**
3. Open the link GitHub gives you on your phone
4. **iPhone:** tap Share → **Add to Home Screen**. **Android:** tap ⋮ → **Install app**

## Ideas to try with Claude Code

- "Add sound effects when I catch a star"
- "Add a shield power-up that protects me from one asteroid"
- "Change the level time to 10 seconds"
- "Add a new galaxy colour called Arctic Blue"
