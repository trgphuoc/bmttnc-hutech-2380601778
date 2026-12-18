import asyncio
import tornado.websocket


class WebSocketClient:

    def __init__(self):

        self.connection = None

        self.url = (
            "ws://127.0.0.1:8888/websocket/"
        )

    async def start(self):

        while True:

            try:

                print("Reading...")

                self.connection = await (
                    tornado.websocket.websocket_connect(
                        self.url,
                        ping_interval=10,
                        ping_timeout=10
                    )
                )

                print("Connected to server!")

                while True:

                    message = await (
                        self.connection.read_message()
                    )

                    if message is None:
                        print("Disconnected, reconnecting...")
                        break

                    print(
                        f"Received word from server: "
                        f"{message}"
                    )

            except Exception as e:

                print(f"Connection error: {e}")

            finally:

                if self.connection is not None:
                    self.connection.close()
                    self.connection = None

            print("Retrying in 3 seconds...")

            await asyncio.sleep(3)


async def main():

    client = WebSocketClient()

    await client.start()


if __name__ == "__main__":

    try:
        asyncio.run(main())

    except KeyboardInterrupt:
        print("\nClient stopped.")
