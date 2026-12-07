"""Pure engineering calculations. Thresholds are supplied by each media unit."""
from __future__ import annotations
from dataclasses import dataclass

def efficiency(c_in: float, c_out: float) -> float:
    return 0.0 if c_in == 0 else (c_in - c_out) / c_in * 100
def differential_pressure(p_in: float, p_out: float) -> float: return p_in - p_out
def treated_volume(flow_m3h: float, hours: float) -> float: return flow_m3h * hours
def solids_loading(flow_m3h: float, tss_mgl: float, hours: float) -> float: return flow_m3h * tss_mgl * hours / 1000
def bed_loading(flow_m3h: float, area_m2: float) -> float: return 0.0 if area_m2 == 0 else flow_m3h / area_m2
def ufrv(flow_m3h: float, hours: float, area_m2: float) -> float: return 0.0 if area_m2 == 0 else treated_volume(flow_m3h, hours) / area_m2
def ebct(bed_volume_m3: float, flow_m3h: float) -> float: return 0.0 if flow_m3h == 0 else bed_volume_m3 / flow_m3h * 60
def bed_volumes(treated_m3: float, bed_volume_m3: float) -> float: return 0.0 if bed_volume_m3 == 0 else treated_m3 / bed_volume_m3
def adsorption_loading(flow_m3h: float, c_in_mgl: float, c_out_mgl: float, hours: float) -> float: return flow_m3h * max(c_in_mgl-c_out_mgl, 0) * hours / 1000
def normalized_dp(dp: float, baseline_dp: float) -> float: return 0.0 if baseline_dp == 0 else dp / baseline_dp
def salt_rejection(feed_ec: float, permeate_ec: float) -> float: return 0.0 if feed_ec == 0 else (1-permeate_ec/feed_ec)*100
def salt_passage(feed_ec: float, permeate_ec: float) -> float: return 0.0 if feed_ec == 0 else permeate_ec/feed_ec*100
def recovery(permeate_m3h: float, feed_m3h: float) -> float: return 0.0 if feed_m3h == 0 else permeate_m3h/feed_m3h*100
def metal_loading(flow_m3h: float, concentration_mgl: float, hours: float) -> float: return flow_m3h * concentration_mgl * hours / 1000
def operating_capacity(removed_kg: float, resin_volume_l: float) -> float: return 0.0 if resin_volume_l == 0 else removed_kg / resin_volume_l
def pri(before: float, after: float, reference: float) -> float: return 100.0 if reference == before and after >= reference else (after-before)/(reference-before)*100 if reference != before else 0.0
