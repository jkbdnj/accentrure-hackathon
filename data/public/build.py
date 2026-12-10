import json, re, sys, pandas as pd
base = sys.argv[1]; raw = base + '/raw/'
g = json.load(open(raw+'bezirksgrenzen_wien.geojson', encoding='utf-8'))
names = {f['properties']['BEZNR']: f['properties']['NAMEK'] for f in g['features']}
area_geo = {f['properties']['BEZNR']: f['properties']['FLAECHE']/1e6 for f in g['features']}
def num(s): return float(str(s).replace('.','').replace(',','.'))
# 1 population + density
p = pd.read_csv(raw+'wien_bez_bevoelkerungsdichte_2002f.csv', sep=';', skiprows=1, dtype=str)
p = p[(p.REF_YEAR=='2025') & (p.DISTRICT_CODE!='90000')]
out = pd.DataFrame({'district_no': p.DISTRICT_CODE.astype(int)//100-900})
out['district_name'] = out.district_no.map(names)
out['year'] = 2025; out['ref_date'] = '2025-01-01'
out['population'] = p.POP_VALUE.map(num).astype(int).values
out['area_km2'] = p.AREA.map(num).values
out['pop_density_per_km2'] = p.POP_DENSITY.map(num).values
out['area_km2_geojson_check'] = out.district_no.map(area_geo).round(2)
out.sort_values('district_no').to_csv(base+'/population_density_2025.csv', index=False)
print('pop total', out.population.sum())
# 2 cars
d = pd.read_csv(raw+'wien_bez_pkw_kw_2011f.csv', sep=';', skiprows=1)
d = d[(d.REF_YEAR==2025) & (d.DISTRICT_CODE.between(90100,92300))]
kw = [c for c in d.columns if c.startswith('KW_')]
d['pkw'] = d[kw].sum(axis=1)
d['pkw_ge_111kw'] = d[['KW_111_130','KW_131_150','KW_151_+']].sum(axis=1)
c = d.groupby('DISTRICT_CODE').agg(pkw_total=('pkw','sum'), pkw_owner_female=('pkw', lambda s: s[d.loc[s.index,'SEX']==2].sum()), pkw_owner_male=('pkw', lambda s: s[d.loc[s.index,'SEX']==1].sum()), pkw_owner_sex3=('pkw', lambda s: s[d.loc[s.index,'SEX']==3].sum())).reset_index()
c.insert(0,'district_no', c.DISTRICT_CODE//100-900); c = c.drop(columns='DISTRICT_CODE')
c.insert(1,'district_name', c.district_no.map(names)); c.insert(2,'year',2025); c.insert(3,'ref_date','2025-12-31')
c = c.merge(out[['district_no','population']], on='district_no')
c['pkw_per_1000_pop_assumption_mixed_dates'] = (c.pkw_total/c.population*1000).round(1)
c = c.drop(columns='population')
c.to_csv(base+'/car_stock_2025.csv', index=False)
print('pkw total', c.pkw_total.sum())
# 3 OSM charging stations
def pip(x,y,ring):
    ins=False; n=len(ring); j=n-1
    for i in range(n):
        xi,yi=ring[i]; xj,yj=ring[j]
        if (yi>y)!=(yj>y) and x < (xj-xi)*(y-yi)/(yj-yi)+xi: ins = not ins
        j=i
    return ins
polys=[]
for f in g['features']:
    geom=f['geometry']; ps = [geom['coordinates']] if geom['type']=='Polygon' else geom['coordinates']
    polys.append((f['properties']['BEZNR'], ps))
def district(x,y):
    for nr, ps in polys:
        for poly in ps:
            if pip(x,y,poly[0]) and not any(pip(x,y,h) for h in poly[1:]): return nr
    return None
o = json.load(open(raw+'osm_charging_stations_wien.json', encoding='utf-8'))
rows=[]
def kw_of(v):
    m = re.findall(r'(\d+(?:[.,]\d+)?)\s*(kW|W)?', v or '', re.I)
    vals=[]
    for a,u in m:
        a=float(a.replace(',','.')); vals.append(a/1000 if (u and u.upper()=='W' and a>1000) else a)
    return max(vals) if vals else None
for e in o['elements']:
    lat = e.get('lat', e.get('center',{}).get('lat')); lon = e.get('lon', e.get('center',{}).get('lon'))
    t = e.get('tags',{})
    outs = {k:v for k,v in t.items() if re.match(r'socket:[^:]+:output$',k)}
    powers=[kw_of(v) for v in outs.values()]; powers=[p for p in powers if p]
    cap = t.get('capacity'); cap = int(cap) if cap and cap.isdigit() else None
    rows.append(dict(osm_type=e['type'], osm_id=e['id'], lat=lat, lon=lon, district_no=district(lon,lat),
        access=t.get('access'), capacity=cap, max_socket_output_kw=max(powers) if powers else None,
        sockets=';'.join(sorted(k.split(':')[1] for k in t if re.match(r'socket:[^:]+$',k))),
        operator=t.get('operator'), network=t.get('network'), name=t.get('name')))
s = pd.DataFrame(rows)
s = s[s.district_no.notna()].copy(); s['district_no']=s.district_no.astype(int)
s.insert(5,'district_name', s.district_no.map(names))
s['is_public'] = ~s.access.isin(['private','no','permit','employees','delivery','residents'])
s.to_csv(base+'/osm_charging_stations_vienna_2026-12-10.csv', index=False)
pub = s[s.is_public]
a = pd.DataFrame({'district_no':range(1,24)}); a['district_name']=a.district_no.map(names); a['year']=2026; a['ref_date']='2026-12-10'
grp = pub.groupby('district_no')
a['osm_public_stations'] = a.district_no.map(grp.size()).fillna(0).astype(int)
a['osm_stations_with_capacity'] = a.district_no.map(grp.capacity.count()).fillna(0).astype(int)
a['osm_capacity_sum_tagged'] = a.district_no.map(grp.capacity.sum()).fillna(0).astype(int)
a['osm_points_est_assumption'] = a.district_no.map(grp.capacity.apply(lambda x: x.fillna(1).sum())).fillna(0).astype(int)
a['osm_stations_ge_50kw'] = a.district_no.map(pub[pub.max_socket_output_kw>=50].groupby('district_no').size()).fillna(0).astype(int)
a['osm_stations_with_power_tag'] = a.district_no.map(grp.max_socket_output_kw.count()).fillna(0).astype(int)
a['osm_nonpublic_stations'] = a.district_no.map(s[~s.is_public].groupby('district_no').size()).fillna(0).astype(int)
a.to_csv(base+'/charging_stations_osm_by_district_2026.csv', index=False)
print('osm total', len(o['elements']), 'in vienna', len(s), 'public', len(pub), 'cap tagged', pub.capacity.notna().sum(), 'power tagged', pub.max_socket_output_kw.notna().sum())
print(a.to_string())
