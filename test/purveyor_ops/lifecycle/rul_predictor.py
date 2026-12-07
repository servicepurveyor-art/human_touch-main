from __future__ import annotations
from dataclasses import dataclass
from .calculations import pri
from .thresholds import MediaThresholds
@dataclass
class CyclePoint: volume_m3: float; days: float; efficiency_pct: float; outlet_value: float | None = None
@dataclass
class Prediction: status: str; deterioration_per_m3: float; rul_volume_m3: float | None; rul_days: float | None; reason: str
def linear_deterioration(points: list[CyclePoint]) -> float:
    if len(points) < 2: return 0.0
    a,b=points[-2],points[-1]; dv=b.volume_m3-a.volume_m3
    return max(0.0,(a.efficiency_pct-b.efficiency_pct)/dv) if dv>0 else 0.0
def predict_rul(points: list[CyclePoint], thresholds: MediaThresholds, avg_daily_volume_m3: float) -> Prediction:
    if not points: return Prediction('Healthy',0,None,None,'No operating cycles recorded')
    latest=points[-1]; d=linear_deterioration(points); target=thresholds.min_efficiency_pct
    if latest.efficiency_pct <= target: return Prediction('Replace Media',d,0,0,'Efficiency is at or below the replacement floor')
    rul_v=(latest.efficiency_pct-target)/d if d>0 else None
    rul_d=rul_v/avg_daily_volume_m3 if rul_v is not None and avg_daily_volume_m3>0 else None
    status='Warning - Approaching Replacement' if rul_d is not None and rul_d<30 else 'Healthy'
    return Prediction(status,d,rul_v,rul_d,'Trend-based efficiency projection')
def classify_recovery(before: float, after: float, reference: float, thresholds: MediaThresholds) -> str:
    r=pri(before,after,reference)
    return 'Reversible' if r>=thresholds.pri_maintenance_pct else 'Irreversible' if r<thresholds.pri_replacement_pct else 'Partial Recovery'
