class Publisher:
    def __init__(self):
        self.subscribers = []

    def subscribe(self, subscriber):
        self.subscribers.append(subscriber)

    def unsubscribe(self, subscriber):
        self.subscribers.remove(subscriber)

    def notify(self, message):
        for subscriber in self.subscribers:
            subscriber.update(message)


class Subscriber:
    def __init__(self, name):
        self.name = name

    def update(self, message):
        print(f"{self.name} received message: {message}")


# Test
publisher = Publisher()

subscriber1 = Subscriber("Subscriber 1")
subscriber2 = Subscriber("Subscriber 2")

publisher.subscribe(subscriber1)
publisher.subscribe(subscriber2)

publisher.notify("New message from publisher")

publisher.unsubscribe(subscriber2)

publisher.notify("Another message from publisher")
```

Kodda `Publisher` klassi yangilik chiqqanda barcha obunachilarga xabar berish uchun javobgardir. `Subscriber` klassi obunachi sifatida ishlaydi va yangilikni qabul qiladi. `subscribe` va `unsubscribe` metodlari obunachilarni ro'yxatga olish va ro'yxatdan chiqarish uchun javobgardir. `notify` metodida yangilikni barcha obunachilarga yuborish uchun javobgardir.
