from math import sqrt
def dp_rate(dp_current, dp_clean, hours): return 0 if hours<=0 else (dp_current-dp_clean)/hours
def turbidity_efficiency(t_in, t_out): return 0 if t_in<=0 else (t_in-t_out)/t_in*100
def solids_in(flow_m3h, tss_in_mgl, hours): return flow_m3h*tss_in_mgl*hours/1000
def solids_retained(flow_m3h, tss_in_mgl, tss_out_mgl, hours): return flow_m3h*max(tss_in_mgl-tss_out_mgl,0)*hours/1000
def time_to_backwash(trigger_increase, current_increase, slope_per_hr): return None if slope_per_hr<=1e-9 else max(0,(trigger_increase-current_increase)/slope_per_hr)
def validation_metrics(predicted, actual, predicted_critical, actual_critical):
    if not actual: return {'mae':0,'rmse':0,'precision':0,'recall':0,'missed_critical_events':0}
    errors=[p-a for p,a in zip(predicted,actual)]; tp=sum(p and a for p,a in zip(predicted_critical,actual_critical)); fp=sum(p and not a for p,a in zip(predicted_critical,actual_critical)); fn=sum((not p) and a for p,a in zip(predicted_critical,actual_critical))
    return {'mae':sum(abs(e) for e in errors)/len(errors),'rmse':sqrt(sum(e*e for e in errors)/len(errors)),'precision':tp/(tp+fp) if tp+fp else 0,'recall':tp/(tp+fn) if tp+fn else 0,'missed_critical_events':fn}
