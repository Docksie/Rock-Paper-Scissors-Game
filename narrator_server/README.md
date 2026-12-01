# Dungeon Narrator server

A small Cloudflare Worker that writes the dungeon's flavor text with Claude.
It exists so the Anthropic API key lives on the server and never in this repo:
anyone who clones the game gets AI narration without a key of their own.

```
game (narrator.py)  --->  this Worker  --->  Claude API
   sends: event, floor,      holds the key,
   player and enemy names    builds the prompt
```

The game only sends an event name from a fixed list plus a few short labels.
The Worker writes the prompt itself, so the public URL cannot be used as a
general Claude endpoint. It also limits each IP address to 20 requests a minute.

Only one person on the team needs to deploy this. Everyone else just plays.

## Deploy (one time)

You need Node.js, a free Cloudflare account, and an Anthropic API key from
https://console.anthropic.com (set a low monthly spend limit there).

```
cd narrator_server
npm install
npx wrangler login
npx wrangler secret put ANTHROPIC_API_KEY
npx wrangler deploy
```

`secret put` asks you to paste the key. `deploy` prints the Worker's address,
which looks like `https://rps-dungeon-narrator.<your-name>.workers.dev`.

Paste that address into `NARRATOR_URL` near the top of `narrator.py` and commit
it. The address is safe to commit. The key is not, and it is never in a file.

## Check that it works

Open the address in a browser. You should see `{"status":"ok", ...}`.
Then, from the game folder:

```
python narrator.py
```

This prints one line of narration for every event. If the lines change each
time you run it, the AI narrator is live. If they repeat from a small set,
the game is using its pre-written lines and the server was not reached.

## Change the model

`MODEL` in `wrangler.toml` picks the Claude model. Run `npx wrangler deploy`
again after changing it.

## Run it locally

Create a file named `.dev.vars` in this folder containing
`ANTHROPIC_API_KEY=your-key` (it is git-ignored), then:

```
npx wrangler dev
```

Point the game at it with the `NARRATOR_URL` environment variable set to
`http://127.0.0.1:8787`.

## Using the narrator in the game

```python
from narrator import narrate

print(narrate("enter_floor", player=player, floor=3))
print(narrate("encounter", player=player, enemy=enemy, floor=3))
print(narrate("victory", player=player, enemy=enemy, detail="won with Rock"))
```

Events: `enter_dungeon`, `enter_floor`, `encounter`, `round_win`, `round_loss`,
`round_draw`, `victory`, `defeat`, `flee`, `loot`, `return_to_town`,
`boss_encounter`, `boss_victory`.

To add an event, add it to `EVENTS` in `src/index.js` (and redeploy) and to
`FALLBACK_LINES` in `narrator.py`.
