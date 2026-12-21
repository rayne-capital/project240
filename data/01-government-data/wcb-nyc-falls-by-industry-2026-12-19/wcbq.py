import urllib.request, urllib.parse, json, sys
def q(params):
    url="https://data.ny.gov/resource/jshw-gkgu.json?"+urllib.parse.urlencode(params)
    return json.load(urllib.request.urlopen(url,timeout=120))
nyc="('BRONX','KINGS','NEW YORK','QUEENS','RICHMOND')"
where=f"injured_in_county_name in {nyc} AND wcio_cause_of_injury_code in ('25','26','28','75') AND accident_date between '2015-01-01T00:00:00' and '2024-12-31T23:59:59'"
r=q({"$select":"industry_code,date_extract_y(accident_date) as y,count(*) as n,sum(case(atty_rep_ind='Y',1,true,0)) as law","$where":where,"$group":"industry_code,y","$limit":"5000"})
json.dump(r,open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'wcb_ind.json'),'w'))
print(len(r)); print(r[:3])
