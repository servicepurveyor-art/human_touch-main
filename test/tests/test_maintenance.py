from purveyor_ops.maintenance.backwash import *
from purveyor_ops.maintenance.predictor import *
from purveyor_ops.maintenance.turbidity import *
def test_backwash_math_and_routing():
    a=vessel_area(1); assert round(a,5)==0.7854; assert round(backwash_flow(a,10),4)==7.854; assert backwash_volume(7.854,30)==3.927
    assert route_action('RO_Membrane')=='Flush / CIP'; assert route_action('Water_Softener')=='Brine regeneration'
def test_predictor_and_turbidity():
    assert dp_rate(1,.5,10)==.05; assert time_to_backwash(.7,.5,.05)==4; assert turbidity_efficiency(10,2)==80
    assert solids_in(5,100,4)==2; assert solids_retained(5,100,20,4)==1.6; assert statistical_warning([1,1,1])==1
    assert classify(.05,.1,.3,1)=='Target'; assert classify(.5,.1,.3,1)=='Warning'; assert classify(1.2,.1,.3,1)=='Critical'
