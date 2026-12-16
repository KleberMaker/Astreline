import bpy,bmesh,numpy as np,math,random,sys,os,time
from pathlib import Path
from math import sin,cos,pi,sqrt,exp,atan2,asin,acos,radians as rad
from mathutils import Vector as V,Matrix,Quaternion
SRC=Path(__file__).parent.resolve();D=SRC.parent
ROOT=D.parents[2]
mode=sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
S.name='Astreline 02   ·   Atelier du personnage'
bpy.context.preferences.filepaths.save_version=0
R=S.render
start=time.time();rng=random.Random(920)
def mod(n):
 path=SRC/(n+'.py')
 if path.exists():exec(compile(path.read_text(encoding="utf-8-sig"),str(path),'exec'),globals());print(n,round(time.time()-start,1),flush=True)
mod('outils')
mod('visage')
if mode!='cran':mod('cheveux')
if mode not in ('cran','tete'):
 mod('corps');mod('extremites');mod('armature')
mod('studio')
if mode=='sauve':mod('livrer')
elif mode in ('cran','tete'):previewHead()
elif mode in ('forme','geste','prise','controle'):previewBody()

