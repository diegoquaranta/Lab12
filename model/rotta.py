from dataclasses import dataclass
from datetime import timedelta
from decimal import Decimal


@dataclass
class Rotta:
    id : int
    id_magazzino1: int
    id_magazzino2 : int
    distanza : Decimal
    tipo_strada :str
    durata : timedelta
    anno : int

    def __str__(self):
        return (f"{self.id}, {self.id_magazzino1}, {self.id_magazzino2},"
                f" {self.distanza}, {self.tipo_strada}, {self.durata}, {self.anno}")

    def __hash__(self):
        return hash(self.id)