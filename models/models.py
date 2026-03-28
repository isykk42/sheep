from pydantic import BaseModel

class Sheep(BaseModel):
    id: int
    name: str
    breed: str
    sex: str

def add_sheep(self, sheep: Sheep) -> Sheep:
    if sheep.id in self.data:
        raise ValueError("Sheep with this ID already exists")
    self.data[sheep.id] = sheep
    return sheep