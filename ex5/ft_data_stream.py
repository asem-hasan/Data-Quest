import random
import typing


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    players = ["alice", "bob", "charlie", "david"]
    actions = [
      "run", "eat", "sleep", "grab", "move",
      "climb", "swim", "release"
    ]
    while True:
        player = random.choice(players)
        action = random.choice(actions)
        yield (player, action)


def consume_event(
    list: list[tuple[str, str]]
) -> typing.Generator[tuple[str, str], None, None]:
    while len(list) > 0:
        event = random.choice(list)
        list.remove(event)
        yield event


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    event_gen = gen_event()
    for i in range(1000):
        event = next(event_gen)
        print(f"Event {i}: Player {event[0]} did action {event[1]}")
    list_of_events = [next(event_gen) for _ in range(10)]
    print(f"Built list of 10 events: {list_of_events}")
    for event in consume_event(list_of_events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {list_of_events}")
