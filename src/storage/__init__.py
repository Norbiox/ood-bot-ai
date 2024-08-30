import json
from typing import ClassVar

type Hash = str
type Payload = tuple[int, int]


class Storage:
    data: ClassVar[dict[Hash, Payload]] = {}

    async def upsert(self, hash_value: Hash, payload: Payload) -> None:
        self.data[hash_value] = payload
        file_path = "storage.json"
        with open(file_path, "w") as file:  # noqa: ASYNC230, PTH123, PLW1514
            json.dump(self.data, file)

    async def get(self, hash_value: Hash) -> Payload | None:
        return self.data.get(hash_value, None)
