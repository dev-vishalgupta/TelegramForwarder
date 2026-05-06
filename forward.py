from telethon import TelegramClient
from telethon.tl.functions.messages import ForwardMessagesRequest
from config import *

import asyncio
import os

SAVE_FILE = "last.txt"

client = TelegramClient('session', API_ID, API_HASH)

def load_last():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r") as f:
            return int(f.read())
    return 0

def save_last(msg_id):
    with open(SAVE_FILE, "w") as f:
        f.write(str(msg_id))

async def main():
    await client.start()

    print("Logged in!")

    source = await client.get_entity(SOURCE_GROUP)
    destination = await client.get_entity(DESTINATION_GROUP)

    last_id = load_last()

    batch = []

    async for message in client.iter_messages(
        source,
        reply_to=SOURCE_TOPIC,
        reverse=True
    ):

        if message.id <= last_id:
            continue

        batch.append(message.id)

        if len(batch) >= BATCH_SIZE:

            try:

                await client(
                    ForwardMessagesRequest(
                        from_peer=source,
                        id=batch,
                        to_peer=destination,
                        top_msg_id=DESTINATION_TOPIC,
                        drop_author=HIDE_AUTHOR
                    )
                )

                save_last(batch[-1])

                print(f"Forwarded till: {batch[-1]}")

                batch = []

                await asyncio.sleep(DELAY)

            except Exception as e:
                print("Error:", e)
                await asyncio.sleep(5)

asyncio.run(main())