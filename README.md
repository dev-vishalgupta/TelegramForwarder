# Telegram Topic Forwarder

A Python tool for forwarding messages between Telegram forum topics using Telethon.

## Features

- Topic-to-topic forwarding
- Batch forwarding
- Resume support
- Hide original sender
- Fast forwarding
- Progress saving

---

## Installation

Clone repository:

```bash
git clone https://github.com/dev-vishalgupta/TelegramForwarder.git
```

Move into folder:

```bash
cd TelegramForwarder
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Configuration

Rename:

```plaintext
config_example.py
```

to:

```plaintext
config.py
```

Then fill:

- API_ID
- API_HASH
- source topic info
- destination topic info

---

## Running

```bash
python forward.py
```

---

## How To Get Topic IDs

Example topic link:

```plaintext
https://t.me/c/3506919617/9828
```

Means:

```python
SOURCE_GROUP = -1003506919617
SOURCE_TOPIC = 9828
```

---

## Requirements

- Python 3.10+
- Telegram account
- Telethon

---

## Disclaimer

Use responsibly and follow Telegram Terms of Service.