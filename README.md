# 🍮 The case of the missing flan

Somebody ate the flan. The dog looks guilty, but the dog always looks guilty. The teenager says he was asleep, and that is exactly what someone who ate a flan would say.

This is a tiny Bayesian network, written from scratch in Python, that weighs the clues and changes its mind every time a new one shows up. It is the code for the article "Redes bayesianas: a arte de mudar de ideia com método", published in Portuguese on the blog psilva1982.dev.

The network itself uses nothing but the standard library. Built with Python 3.13, and 3.11 or newer should do.

## 🔎 Open the investigation

You need [uv](https://docs.astral.sh/uv/).

```bash
git clone https://github.com/psilva1982/blog_article_python_bayesian_network
cd blog_article_python_bayesian_network
uv sync --no-dev
uv run --no-dev flan-detective investigate
```

```text
🌅 An ordinary morning
   dog 16% · teen 15%
🍮 The flan is gone
   dog 56% · teen 48%
🐾 Paw prints on the chair
   dog 90% · teen 23%
🚪 The door was closed all night
   dog 48% · teen 53%
🥄 A dirty spoon on the table
   dog 17% · teen 95%
```

The numbers don't add up to 100%, and that's fine: the two of them may be partners in crime, and there is always a mysterious third party. 👀

## 🗺️ The suspects and the clues

```mermaid
graph TD
    door_open --> dog
    teen_awake --> teen
    dog --> flan_gone
    teen --> flan_gone
    dog --> paw_prints
    teen --> dirty_spoon
```

## 🧐 Interrogate the network

```bash
uv run --no-dev flan-detective ask teen flan_gone=yes paw_prints=yes
```

Other things it can do:

| Command | What happens |
|---|---|
| `mammogram` | Answers a question that 95 out of 100 physicians got wrong 🩺 |
| `study` | Learns the tables from simulated nights 📚 |
| `arrows` | Turns an arrow around and checks if the data notices (it doesn't) 🔄 |
| `cost` | Watches brute force suffer as the network grows 🥵 |

## 🧪 Check the detective's work

```bash
uv sync
uv run pytest
```

This one also installs [pgmpy](https://github.com/pgmpy/pgmpy), a real library, and checks that it reaches the same verdicts.

## 🗂️ Who does what

| File | Role |
|---|---|
| `src/flan_detective/network.py` | The whole Bayesian network, with inference |
| `src/flan_detective/cases.py` | The flan, the mammogram and a whisper game |
| `src/flan_detective/learning.py` | Simulates nights and learns from them |
| `src/flan_detective/library.py` | The same network, in pgmpy |
| `src/flan_detective/__main__.py` | The commands |

## ⚠️ Before you hire this detective

- He visits every possible world, so 20 variables already take several seconds. For real work, use a library.
- The probabilities were made up. No teenagers were consulted. 🤷
- `mammogram` is a classic exercise with textbook numbers, not medical advice.
