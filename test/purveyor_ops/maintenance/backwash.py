from math import pi
def differential_pressure(p_in, p_out): return p_in-p_out
def dp_increase(current, clean): return current-clean
def flow_loss_percent(initial, current): return 0 if initial<=0 else (initial-current)/initial*100
def vessel_area(diameter_m): return pi*diameter_m**2/4
def backwash_flow(area_m2, superficial_velocity_mh): return area_m2*superficial_velocity_mh
def backwash_volume(flow_m3h, duration_mins): return flow_m3h*duration_mins/60
ROUTES={'Sand_Multimedia':'Backwash','Activated_Carbon':'Backwash / inspect adsorption','Sediment_Cartridge':'Replace','RO_Membrane':'Flush / CIP','Iron_Manganese':'Backwash / chemical regeneration','Water_Softener':'Brine regeneration'}
def route_action(technology): return ROUTES.get(technology,'Inspect')
def decide(current_dp, clean_dp, trigger_increase, dp_rate_per_hr, technology, recovery_failed=False):
    if recovery_failed: return {'state':'Recovery_Failure','action':route_action(technology),'reason':'Post-maintenance recovery below configured PRI threshold','hours_to_event':0}
    remaining=trigger_increase-dp_increase(current_dp,clean_dp); hours=remaining/dp_rate_per_hr if dp_rate_per_hr>0 else None
    if remaining<=0: return {'state':'Critical','action':route_action(technology),'reason':'Differential pressure trigger reached','hours_to_event':0}
    if hours is not None and hours<24: return {'state':'Warning','action':route_action(technology),'reason':'Predicted trigger within 24 hours','hours_to_event':hours}
    return {'state':'Normal','action':route_action(technology),'reason':'Hydraulics within configured band','hours_to_event':hours}
