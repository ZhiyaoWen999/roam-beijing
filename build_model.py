"""Blender 3.6, offline metre-scale models. Coordinates below in engine X, up Y, aft Z."""
import bpy, math, random, json, mathutils, struct, os
from math import pi,cos,sin,sqrt
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
seed=random.Random(8921)
groups={}
part='hull'
def face(verts,m='cedar'):
 v,f=groups.setdefault((part,m),([],[]))
 i=len(v)
 v.extend([(x,-z,y) for x,y,z in verts])
 f.append(tuple(range(i,len(v))))
def solid(p,q,m):
 face(p[::-1],m);face(q,m)
 for i in range(len(p)):face([p[i-1],p[i],q[i],q[i-1]],m)
def plank(x,y,z,w,h,d,m='cedar',slope=0):
 def ring(Z):return [(x+i*w*.5,y+j*h+slope*w*i/2,Z) for i,j in [(-1,0),(1,0),(1,1),(-1,1)]]
 solid(ring(z-d*.5),ring(z+d*.5),m)
def rod(a,b,r,m='brass',n=8,s=None):
 a,b=Vector(a),Vector(b)
 if (b-a).length<.0001:return
 d=(b-a).normalized()
 l=d.orthogonal().normalized();u=d.cross(l)
 def pts(p,R):return [p+R*(cos(2*pi*i/n)*l+sin(2*pi*i/n)*u) for i in range(n)]
 solid(pts(a,r),pts(b,r if s==None else s),m)
def oval(x,y,z,w,h,d,m,n=8,t=5):
 rings=[]
 for j in range(t+1):
  a=pi*(j/t-.5)
  rings.append([(x+cos(a)*w*cos(2*pi*i/n),y+sin(a)*h,z+cos(a)*d*sin(2*pi*i/n))for i in range(n)])
 for P,Q in zip(rings,rings[1:]):
  for i in range(n):face([P[i-1],P[i],Q[i],Q[i-1]],m)
def rope(pts,r,m='hemp',n=6):
 for a,b in zip(pts,pts[1:]):rod(a,b,r,m,n)
def breadth(z):return 1.075-.69*(abs(z/3.26)**3.35)
def deck(z):return .56+.23*(abs(z/3.26)**3.4)
# Tapered carvel hull. Individual planks, a curved sheer strake, inlaid mouldings and bronze pins.
for side in [-1,1]:
 for k in range(28):
  a=-3.26+k*6.52/28;b=a+6.52/28
  for lo,hi,shift,m in [(-.79,-.38,-.048,'pitch'),(-.38,-.24,-.01,'red'),(-.24,-.09,0,'cedar'),(-.09,.05,0,'red'),(.052,.086,.011,'brass'),(.086,.146,.006,'teak')]:
   def F(z):
    return [(side*(breadth(z)+shift+o+min(h,0)*.4),deck(z)+h,z) for h,o in [(lo,0),(hi,0),(hi,-.082),(lo,-.082)]]
   solid(F(a),F(b),m)
  for dy,r,m in [(.147,.042,'teak'),(.168,.012,'brass')]:
   rod([side*(breadth(a)-.04),deck(a)+dy,a],[side*(breadth(b)-.04),deck(b)+dy,b],r,m)
  if k%2==0:oval(side*(breadth(a)-.04),deck(a)+.19,a,.014,.008,.014,'brass',8,3)
 for k in range(13):
  z=-2.9+k*.48;x=side*(breadth(z)-.134)
  plank(x,.14,z,.066,deck(z)-.014,.073,'cedar')
  oval(x,deck(z)+.054,z,.012,.009,.012,'brass',6,3)
 for z in (-2.54,-1.93,-1.20):
  x=side*(breadth(z)-.08); y=deck(z)
  rod([x,y,z],[x,y+.368,z],.044,'red')
  for y1 in (.14,.306,.36):rod([x,y+y1,z],[x,y+y1+.022,z],.052,'brass',14)
  oval(x,y+.42,z,.055,.069,.055,'brass',22,12)
 rope([(side*(breadth(z)-.08),deck(z)+.34,z) for z in (-2.54,-2.28,-1.93,-1.56,-1.2)],.042,'teak',10)
 # Coiled mooring line wound round the bow cleat.
 for z in [-2.91,-2.61]:
  x=.26*side
  rod([x,.71,z],[x,.87,z],.035)
  rod([x,.852,z-.084],[x,.852,z+.084],.022,'brass')
for j in range(19):
 a=(j-9)*.101
 plank(a,.235,0,.097,.076,4.72,'cedar' if j%3 else 'light')
for i in range(10):
 z=-3.19+.149*i
 plank(0,deck(z)-.142,z,2*breadth(z)-.16,.096,.144,'cedar' if i%2 else 'light',0)
 for side in (-1,1):
  oval(side*(breadth(z)-.145),deck(z)-.044,z,.012,.004,.012,'nail',6,3)
plank(0,.19,-1.805,1.712,.405,.066,'teak')
for z in (-3.26,3.26):
 plank(0,-.025,z,.79,.94,.073,'red')
 plank(0,.9,z,.834,.072,.089,'teak')
 plank(0,.862,z,.814,.029,.082,'brass')
for z in (-1.21,1.24,2.17):
 for x in [-.66,.66]:plank(x,.26,z,.08,.257,.232,'teak')
 for f in [-1,1]:plank(0,.51,z+f*.079,breadth(z)*1.72,.064,.154,'cedar')
for n in range(6):
 rope([(-.29+(.112+.021*n)*cos(i*pi/22),.58+.012*n+sin(i*pi/22)*.022,-2.305+(.101+.021*n)*sin(i*pi/22)) for i in range(45)],.015,'hemp',8)
rope([(-.28+.128*sin(i*.37),.60+.12*(i/28)**2,-2.34-i*.025) for i in range(29)],.016)
for s in [-1,1]:
 for z in [.12,1.29,2.36]:
  rod([s*.892,.53,z],[s*.892,2.05,z],.049,'red',10)
  for y in (.684,.841,1.85,1.98):rod([s*.892,y,z],[s*.892,y+.04,z],.06,'brass')
 # suspended silk lanterns
 x=s*.886;z=-.014
 rod([x,1.79,z],[x,1.973,z],.009,'brass')
 oval(x,1.623,z,.117,.194,.117,'silk',18,12)
 for k in range(13):
  a=k*2*pi/13
  rope([(x+.119*cos(a)*sin(j*pi/10),1.623+.191*cos(j*pi/10),z+.119*sin(a)*sin(j*pi/10))for j in range(1,10)],.0029,'brass',4)
 for y in (1.43,1.79):rod([x,y,z],[x,y+.032,z],.063,'brass',18)
 rod([x,1.437,z],[x,1.28,z],.006,'red',8,.023)
 oval(x,1.39,z,.02,.026,.02,'brass')
 for z1 in [0,1.28,2.5]:
  rope([(s*(1-.05*i),2.00+.353*sin(i/20*pi/2),z1) for i in range(21)],.027,'brass')
for j in range(-18,18):
 x=j/18;u=(j+1)/18
 h=lambda v:2.01+.35*cos(pi*v*.5)
 face([[x,h(x),-.04],[u,h(u),-.04],[u,h(u),2.53],[x,h(x),2.53]],'jade')
 if not j%3:rod([x,h(x),-.06],[x,h(x),2.55],.014,'brass')
# Cleat base plates, a bronze medallion and pinned edge band.
for d in [-1,1]:
 for z in (-2.91,-2.61):
  plank(d*.26,deck(z)-.049,z,.138,.019,.131,'brass')
  rod([d*.26,deck(z)-.044,z],[d*.26,.733,z],.03,'brass',12)
 x=d*(breadth(-1.20)-.08)
 for i in range(6):
  rod([x,.739+i*.019,-1.2],[x,.755+i*.019,-1.2],.0523,'hemp',13)
 for a in range(1):
  for f in (-1,1):
   z=-1.21+f*.084
   oval(.778*d,.575,z,.011,.005,.011,'brass',10,3)
for i in range(18):
 j=2*pi/18*i;k=j+2*pi/18
 rod([.114*cos(j),.61+.114*sin(j),-1.763],[.114*cos(k),.61+.114*sin(k),-1.763],.012,'brass',8)
plank(0,.56,-1.753,.097,.086,.017,'brass')
# Stone arch bridge. Pier spacings and crowns are reconstructed approximations.
part='bridge'
width=[11.25-.565*abs(i-8)for i in range(17)];scale=150/sum(width)
top=lambda x:7.63-3.68*abs(x/75)**1.85
edge=-75;arches=[]
for i,w in enumerate(width):
 w*=scale;x=edge+w/2;r=w*.417;t=top(x);rise=t-2.15+.58*abs(i-8)/8;y=t-rise-1.13
 arches.append(dict(x=x,r=r,y=y,rise=rise,t=t))
 def arc(a,z,v=0):return (x+(r+v)*cos(a),y+(rise+v)*sin(a),z)
 count=29 if abs(i-8)<4 else 21
 for j in range(count):
  a=j*pi/count;b=(j+1)*pi/count
  for s in [-1,1]:
   p,q=arc(a,4*s),arc(b,4*s)
   face([p,q,(q[0],top(q[0]),4*s),(p[0],top(p[0]),4*s)],'brick')
   def wedge(z):return [arc(a+.001,z),arc(b-.001,z),arc(b-.001,z,.435),arc(a+.001,z,.435)]
   solid(wedge(3.99*s),wedge((4.129+.019*(j%2))*s),'marble' if j%3 else 'stone')
   rod(arc(a,4.106*s,.448),arc(b,4.106*s,.448),.049,'stone',5)
  face([arc(a,-4),arc(b,-4),arc(b,4),arc(a,4)],'vault')
 for s in [-1,1]:
  X=x+s*r;U=x+s*w/2
  for d in [-1,1]:
   face([(X,-.14,4*d),(U,-.14,4*d),(U,top(U),4*d),(X,top(X),4*d)],'brick')
   if s>0 and i<16:
    plank(U,-.28,d*4.02,(w/2-r)*1.96,.55,.57,'bottom')
    plank(U,.27,d*4.04,(w/2-r)*2.04,.138,.66,'stone')
    plank(U,.408,d*4.02,(w/2-r)*1.69,.44,.36,'stone')
    plank(U,.835,d*4.02,(w/2-r)*1.89,.115,.46,'marble')
    oval(U,1.04,d*4,(w/2-r)*.76,.27,.23,'stone',12,5)
    # Keystone relief and carved band over the piers.
    H=top(U)
    for f in (-1,1):
     plank(U,H-.51,d*4.048,(w/2-r)*1.45,.13,.149,'stone')
     plank(U,H-.71,d*4.071,.56,.263,.248,'marble')
     oval(U+f*.169,H-.72,4.169*d,.098,.124,.086,'stone',7,4)
    rod([U,H-.832,4.12*d],[U,H-.832,4.39*d],.116,'stone',12,.095)
  face([(X,-.18,-4),(X,-.18,4),(X,y,4),(X,y,-4)],'vault')
 edge+=w
# 64 white balusters per side, each with a small sitting guardian figurine.
for k in range(64):
 x=-75+k*150/63;t=top(x);dx=150/63
 slope=(top(x+dx)-t)/dx
 if k<63:plank(x+dx/2,t+slope*dx*.5-.09,0,dx,.181,8.19,'stone',slope)
 for s in (-1,1):
  z=s*3.84
  if k<63:
   for yy,h,d,m in [(-.269,.133,.658,'stone'),(-.121,.24,.733,'marble'),(.175,.215,.345,'marble'),(.915,.135,.248,'marble'),(1.05,.06,.19,'stone')]:
    plank(x+dx*.5,t+slope*dx*.5+yy,z,dx,h,d,m,slope)
   for a in [.22,.78]:
    plank(x+dx*a,t+slope*dx*a+.27,z,.127,.73,.127,'marble')
    plank(x+dx*a,t+slope*dx*a+.57,z,.19,.206,.19,'stone')
  for off,h,d,m in [(0,1.164,.329,'marble'),(1.127,.094,.375,'stone'),(1.221,.064,.414,'marble'),(1.285,.073,.334,'stone')]:plank(x,t+off,z,d,h,d,m)
  oval(x,t+1.485,z,.147,.163,.155,'marble',6,3)
  oval(x,t+1.64,z+.034*s,.147,.137,.144,'stone',7,4)
  oval(x,t+1.613,z+.14*s,.097,.069,.093,'marble',6,3)
  for u in [-1,1]:
   oval(x+.114*u,t+1.721,z+.024*s,.058,.072,.062,'marble',5,3)
   rod((x+u*.079,t+1.343,z+.118*s),(x+u*.087,t+1.538,z+.089*s),.039,'marble',5)
json.dump(arches,open('arches.json','w'))
# Compute welds, normals, bevels and object grouping in Blender.
import bmesh
mats=['cedar','light','red','teak','brass','nail','hemp','jade','silk','pitch','brick','marble','stone','bottom','vault']
for (name,m),(verts,faces) in groups.items():
 mesh=bpy.data.meshes.new(name+'_'+m);mesh.from_pydata(verts,[],faces);mesh.update()
 obj=bpy.data.objects.new(name+'_'+m,mesh);bpy.context.collection.objects.link(obj)
 mat=bpy.data.materials.new(m);mat.diffuse_color=tuple([v/255 for v in bytes.fromhex(['9f5731','c67d45','943220','623522','d4a14b','463933','d5b98f','14574f','ed5421','352721','9d988f','dad1bb','aaa397','544f46','bcab97'][mats.index(m)])]+[1])
 mesh.materials.append(mat)
 bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.00016);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(mesh);bm.free()
 if name=='hull' and m in ('cedar','red','teak','light') :
  mod=obj.modifiers.new('Soft worn edges','BEVEL');mod.width=.006;mod.segments=2;mod.limit_method='ANGLE';mod.angle_limit=.65
 if m in ('silk','hemp','nail','brass'):
  for poly in mesh.polygons:poly.use_smooth=True
bpy.context.view_layer.update()
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('kunming.blend'),compress=True)
dg=bpy.context.evaluated_depsgraph_get()
buf=bytearray()
info={}
for obj in bpy.context.scene.objects:
 name,m=obj.name.split('_')
 ev=obj.evaluated_get(dg);me=ev.to_mesh();me.calc_loop_triangles();me.calc_normals_split()
 start=len(buf);lookup={};idx=[];V=[]
 for tr in me.loop_triangles:
  for l in tr.loops:
   loop=me.loops[l];v=me.vertices[loop.vertex_index]
   pos=[v.co.x,v.co.z,-v.co.y];norm=[loop.normal.x,loop.normal.z,-loop.normal.y]
   if max(map(abs,norm))<.01:norm=[0,1,0]
   if m=='vault' and pos[1]>1.08 and norm[1]>0:norm=[-a for a in norm]
   if m=='brick' and norm[2]*pos[2]<0:norm=[-a for a in norm]
   key=tuple([round(a*400) for a in pos]+[round(a*127) for a in norm])
   if key not in lookup:lookup[key]=len(V);V.append(key)
   idx.append(lookup[key])
 for v in V:buf.extend(struct.pack('<hhhbbbx',*v))
 for j in idx:buf.extend(struct.pack('<I',j))
 info[m]=[name,start,len(V),len(idx)];ev.to_mesh_clear()
open('models.bin','wb').write(buf);json.dump(info,open('models.json','w'))
print('mesh',sum(k[-1] for k in info.values())//3,len(buf))

