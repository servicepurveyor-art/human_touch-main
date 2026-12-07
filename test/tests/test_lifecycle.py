from purveyor_ops.lifecycle.calculations import *
from purveyor_ops.lifecycle.rul_predictor import *
from purveyor_ops.lifecycle.thresholds import MediaThresholds
def test_shared_equations():
    assert efficiency(100,20)==80; assert differential_pressure(3,1)==2; assert treated_volume(5,4)==20
    assert solids_loading(5,100,4)==2; assert bed_loading(10,2)==5; assert ufrv(10,4,2)==20
def test_technology_equations():
    assert ebct(1,10)==6; assert bed_volumes(100,2)==50; assert adsorption_loading(10,100,20,2)==1.6
    assert normalized_dp(0.8,0.4)==2; assert salt_rejection(500,25)==95; assert salt_passage(500,25)==5
    assert recovery(4,10)==40; assert metal_loading(10,20,2)==0.4; assert operating_capacity(10,100)==.1
def test_recovery_and_rul():
    t=MediaThresholds('RO_Membrane',80,.5,1)
    assert classify_recovery(60,96,100,t)=='Reversible'; assert classify_recovery(60,75,100,t)=='Irreversible'
    p=predict_rul([CyclePoint(0,0,100),CyclePoint(100,10,90)],t,10)
    assert p.rul_volume_m3==100 and p.rul_days==10
