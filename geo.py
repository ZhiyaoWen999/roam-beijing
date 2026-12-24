"""Extract terrain profiles in metres from three Copernicus GLO-30 DSM tiles.
The game uses a local tangent plane. The landmark coordinates are approximate viewpoints."""
import numpy as np, json, math, pathlib, xml.etree.ElementTree as ET
from PIL import Image
from pathlib import Path
r=ET.parse('inputs/palace.osm').getroot()
n={p.attrib['id']:(float(p.attrib['lon']),float(p.attrib['lat'])) for p in r.findall('node')}
w={p.attrib['id']:[n[t.attrib['ref']] for t in p.findall('nd')] for p in r.findall('way')}
a,b=np.array(w['187196435'])
lon,lat=(a+b)/2
vec=(b-a)*[85397,111036]
length=np.linalg.norm(vec)
ux,uy=vec/length
def xz(geo):
 e,h=(np.array(geo)-[lon,lat])*[85397,111036]
 return np.round([ux*e+uy*h,uy*e-ux*h],3).tolist()
def line(key):return [xz(v) for v in w[str(key)]]
houses=[]
for p in r.findall('way'):
 key=p.attrib['id']; tags={t.attrib['k']:t.attrib['v'] for t in p.findall('tag')}
 if 'building' not in tags:continue
 P=line(key)[:-1]
 if len(P)<3:continue
 x,z=np.mean(P,axis=0)
 if -190<x<225 and -122<z<142:
  houses.append([key,tags.get('name',''),P])
coast=line(43959793)[:-1]+line(43959847)
island=line(43959847)[:-1]+line(172899448)
print('axis',lon,lat,'length',length,'heading',math.degrees(math.atan2(uy,ux)),'dimensions',len(coast),len(island))
print('houses',[(h[0],np.round(np.mean(h[2],axis=0)).tolist()) for h in houses]);print('coast near bridge',[[round(x),round(z)] for x,z in coast if abs(z)<75 and abs(x)<99])
geo={'anchor':[lon,lat],'axis':[ux,uy],'span':round(length,3),'buildings':houses,'lake':coast,'island':island}
Path('lake.json').write_text(json.dumps(geo,separators=(',',':')),encoding='utf-8')
# 0 degrees faces north, clockwise. For the lake the camera looks along the normal to the bridge towards the southwest.
points=[('Kunming',lon,lat,math.degrees(math.atan2(-uy,ux))%360),('Mutianyu',116.5619,40.4380167,112),('Taihe',116.39078,39.91714,358),('Beihai',116.3831,39.9247,12),('Shijia',116.41217,39.9164,91),('Simatai',117.243984,40.648913,79)]
T={}
for i,j in ((39,116),(40,116),(40,117)):
 im=Image.open(Path('inputs')/f'Copernicus_DSM_COG_10_N{i}_00_E{j}_00_DEM.tif')
 assert im.size==(3600,3600) and im.tag_v2[33922][3]==j and im.tag_v2[33922][4]==i+1
 T[(i,j)]=np.asarray(im)
def heights(lon,lat):
 lon,lat=np.broadcast_arrays(np.atleast_1d(lon),np.atleast_1d(lat))
 x=(lon-116)*3600;v=(41-lat)*3600
 h=np.zeros_like(x,dtype=float);weights=h.copy()
 for m in (0,1):
  for l in (0,1):
   u=np.floor(x).astype(int)+m;j=np.floor(v).astype(int)+l
   w=(1-np.abs(x-u))*(1-np.abs(v-j))
   for (a,b),t in T.items():
    use=(u//3600==b-116)&(j//3600==40-a)
    h[use]+=t[j[use]%3600,u[use]%3600]*w[use];weights[use]+=w[use]
 return h/np.maximum(1e-9,weights)
result=[]
for i,(name,x,y,az) in enumerate(points):
 az0=np.deg2rad(az)
 # True horizontal distances and vertical scale. Relative to the local scene origin.
 step=600
 radii=np.unique(np.rint(np.geomspace(125 if i in (1,5) else (175 if i==3 else 240),19500,103))).astype(int)
 azs=np.arange(step)*2*math.pi/step+az0
 X=x+np.sin(azs)[None,:]*radii[:,None]/(111320*math.cos(math.radians(y)))
 Y=y+np.cos(azs)[None,:]*radii[:,None]/111040
 h=heights(X,Y)
 center=float(heights(x,y)[0]);base=np.median(heights(x+np.arange(-3,4)[:,None]/3600,y+np.arange(-3,4)[None,:]/3600))
 level=float(48 if not i else base)
 if i in (1,5):level=float(center)
 print(name,az,'z',round(center,2),round(level,2),'region',h.min(),h.max())
 result.append(dict(name=name,lon=x,lat=y,bearing=round(az,4),z=round(level,2),r=radii.tolist(),n=step))
 np.rint((h-level)*4).astype('<i2').tofile(f'z{i}.raw')
Path('relief.json').write_text(json.dumps(result))

