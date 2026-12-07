from __future__ import annotations
from dataclasses import dataclass
BAR_PER_PSI = 0.0689475729
def psi_to_bar(value): return None if value is None else value*BAR_PER_PSI
def lpm_to_m3h(value): return None if value is None else value*0.06
def liters_to_m3(value): return None if value is None else value/1000
def hour_delta(current, previous): return None if current is None or previous is None else max(0,current-previous)
def derived_readings(p_in=None,p_out=None,flow_m3h=None,operating_hours=None,previous_total_m3=None,current_total_m3=None):
    volume=(current_total_m3-previous_total_m3) if current_total_m3 is not None and previous_total_m3 is not None else (flow_m3h*operating_hours if flow_m3h is not None and operating_hours is not None else None)
    return {'dp_bar':p_in-p_out if p_in is not None and p_out is not None else None,'calculated_volume_m3':max(volume,0) if volume is not None else None}
def validate_reading(data):
    warnings=[]
    if data.get('p_in_bar') is not None and data.get('p_out_bar') is not None and data['p_out_bar']>data['p_in_bar']: warnings.append('Outlet pressure exceeds inlet pressure')
    if data.get('operating_hours_delta',0)<0: warnings.append('Operating hours cannot be negative')
    if data.get('turbidity_out_ntu',0)<0 or data.get('conductivity_out_uscm',0)<0: warnings.append('Water-quality values cannot be negative')
    return warnings
def engine_readiness(system_type, data):
    required=['flow_rate_m3h','operating_hours_delta','p_in_bar','p_out_bar']; missing=[x for x in required if data.get(x) in (None,'')]
    guidance='Core hydraulic inputs complete.' if not missing else 'Add core hydraulic inputs: '+', '.join(missing)
    if system_type in ('RO_BOTTLING','RO_HAEMODIALYSIS') and not data.get('conductivity_out_uscm'): guidance+=' Add permeate conductivity for salt-rejection tracking.'
    if system_type in ('RO_BOTTLING','RO_HAEMODIALYSIS'): guidance+=' RO purity vigilance enabled.'
    return {'complete':not missing,'missing':missing,'guidance':guidance}
