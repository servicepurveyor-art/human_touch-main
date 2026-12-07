from datetime import datetime
def billable_hours(arrival, departure, break_mins=0):
    if not arrival or not departure: return 0
    return max(0,(datetime.fromisoformat(departure)-datetime.fromisoformat(arrival)).total_seconds()/3600-break_mins/60)
def transport_cost(mode, zone_rate=0, round_trip_km=0, rate_per_km=0): return 0 if mode in ('Waived / Included','') else zone_rate if mode=='Zone Flat Rate' else round_trip_km*rate_per_km
def line_total(qty, rate, is_billable=True): return qty*rate if is_billable else 0
def grand_total(time_cost, transport, work, parts, discount=0, tax=0): return max(0,time_cost+transport+work+parts-discount+tax)
def invoice_lines(card):
    lines=[]
    if card.get('time_cost',0): lines.append({'item_code':'SERVICE-LABOR','qty':card.get('billable_hours',0)*card.get('technicians_count',1),'rate':card.get('labor_rate',0),'description':'On-site labor'})
    if card.get('transport_cost',0): lines.append({'item_code':'SERVICE-TRANSPORT','qty':1,'rate':card['transport_cost'],'description':'Transport to site'})
    lines += [{'item_code':x.get('service_item_code'),'qty':x.get('qty',1),'rate':x.get('unit_rate',0),'description':x.get('work_description','')} for x in card.get('work_done_items',[]) if x.get('is_billable',True)]
    lines += [{'item_code':x.get('erpnext_item_code'),'qty':x.get('qty',1),'rate':x.get('unit_rate',0),'description':x.get('item_name','')} for x in card.get('parts_used',[]) if x.get('is_billable',True)]
    return lines
