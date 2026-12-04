from dataclasses import dataclass

@dataclass
class Tratta:
    id: int
    id_stazione1: int
    id_stazione2: int
    anno: int

    def __hash__(self):
        return hash(self.id)
