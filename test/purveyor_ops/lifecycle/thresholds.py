from dataclasses import dataclass
from typing import Literal
Technology = Literal['Sand_Multimedia','Activated_Carbon','Sediment_Cartridge','RO_Membrane','Iron_Manganese','Water_Softener']
@dataclass(frozen=True)
class MediaThresholds:
    technology: Technology
    min_efficiency_pct: float
    max_dp_maintenance_bar: float
    max_dp_replacement_bar: float
    max_outlet_limit: float | None = None
    max_bed_volumes: float | None = None
    pri_maintenance_pct: float = 80
    pri_replacement_pct: float = 50
