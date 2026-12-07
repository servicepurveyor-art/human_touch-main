from statistics import mean,pstdev
def statistical_warning(readings, cap=None):
    if not readings: return cap or 0
    value=mean(readings)+2*pstdev(readings); return min(value,cap) if cap is not None else value
def classify(value, target, warning, critical, baseline=None, use_statistical=True):
    band=statistical_warning(baseline or [],critical) if use_statistical and baseline else warning
    return 'Target' if value<=target else 'Warning' if value<=band else 'Critical'
def turbidity_caveat(technology): return {'Activated_Carbon':'Turbidity cannot confirm adsorption capacity; inspect chlorine/TOC.','RO_Membrane':'Prioritize conductivity, salt passage and SDI15.','Water_Softener':'Test hardness to confirm leakage.'}.get(technology,'Use turbidity with differential pressure and flow context.')
