"""Original offline rigid-transform/pinhole witness; no Blender or Roblox imports.

The declared camera looks along local -Z with local +Y up. Only proper rigid
poses, symmetric perspective, square pixels and no lens shift are modeled.
This is not an Eclipse exporter, a renderer, or destination conformance proof.
"""
from __future__ import annotations
from dataclasses import dataclass
import json
import math

IDENTITY=((1.,0.,0.),(0.,1.,0.),(0.,0.,1.))

def scalar(value, name):
    try: valid=type(value) in (int,float) and math.isfinite(value) and abs(value)<=1e12
    except (OverflowError,TypeError): valid=False
    if not valid:raise ValueError(name+': finite bounded real required; booleans rejected')
    return float(value)

def vector(value, name):
    if not isinstance(value,(list,tuple)) or len(value)!=3:raise ValueError(name+': three coordinates required')
    return tuple(scalar(v,name) for v in value)

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mv(m,v):return tuple(dot(row,v) for row in m)
def transpose(m):return tuple(tuple(m[r][c] for r in range(3)) for c in range(3))
def mm(a,b):return tuple(tuple(dot(row,col) for col in transpose(b)) for row in a)
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(a,s):return tuple(x*s for x in a)

def rotation(value):
    if not isinstance(value,(list,tuple)) or len(value)!=3:raise ValueError('rotation: three rows required')
    r=tuple(vector(row,'rotation') for row in value)
    if any(abs(dot(r[i],r[j])-(1 if i==j else 0))>1e-7 for i in range(3) for j in range(3)):
        raise ValueError('rotation: scale or shear is outside rigid contract')
    det=(r[0][0]*(r[1][1]*r[2][2]-r[1][2]*r[2][1])-r[0][1]*(r[1][0]*r[2][2]-r[1][2]*r[2][0])+r[0][2]*(r[1][0]*r[2][1]-r[1][1]*r[2][0]))
    if abs(det-1)>1e-7:raise ValueError('rotation: reflection is outside proper-rigid contract')
    return r

@dataclass(frozen=True)
class Pose:
    position: tuple=(0.,0.,0.)
    orientation: tuple=IDENTITY
    def __post_init__(self):
        object.__setattr__(self,'position',vector(self.position,'position'))
        object.__setattr__(self,'orientation',rotation(self.orientation))

def compose(parent, local):
    return Pose(add(parent.position,mv(parent.orientation,local.position)),mm(parent.orientation,local.orientation))

def inverse(pose):
    r=transpose(pose.orientation)
    return Pose(scale(mv(r,pose.position),-1),r)

def world_point(pose, point):return add(pose.position,mv(pose.orientation,vector(point,'point')))
def local_point(pose, point):return world_point(inverse(pose),point)
def reparent_preserving_world(world, new_parent):return compose(inverse(new_parent),world)

def positive_units(units):
    units=scalar(units,'units')
    if not 1e-6<=units<=1e6:raise ValueError('units: conversion within 1e-6..1e6 required')
    return units

def change_world_basis(pose, basis, units=1.):
    """Change world basis only, retaining camera-local basis; R' = B R, not B R B^-1."""
    b=rotation(basis);u=positive_units(units)
    return Pose(scale(mv(b,pose.position),u),mm(b,pose.orientation))

def restore_world_basis(pose, basis, units=1.):
    b=transpose(rotation(basis));u=positive_units(units)
    return Pose(scale(mv(b,pose.position),1/u),mm(b,pose.orientation))

def vertical_fov(degrees, aspect, mode='vertical'):
    value=scalar(degrees,'fov');aspect=scalar(aspect,'aspect')
    if not 0<value<180 or not 0.01<=aspect<=100:raise ValueError('invalid perspective FOV or aspect outside 0.01..100')
    if mode not in ('vertical','horizontal','diagonal','max-axis'):raise ValueError('unsupported FOV mode')
    half=math.tan(math.radians(value)/2)
    divisor={'vertical':1.,'horizontal':aspect,'diagonal':math.hypot(aspect,1.),'max-axis':max(aspect,1.)}[mode]
    result=value if mode=='vertical' else math.degrees(2*math.atan(half/divisor))
    if result<1-1e-10 or result>120+1e-10:raise ValueError('canonical vertical FOV outside declared 1..120 degree contract')
    return min(120.,max(1.,result))

def project(camera, point, fov_vertical, aspect, near=0.01):
    near=scalar(near,'near')
    if near<=0:raise ValueError('positive near threshold required')
    vf=vertical_fov(fov_vertical,aspect)
    x,y,z=local_point(camera,point);depth=-z
    if depth<=near:raise ValueError('point at or behind near threshold; no projected witness')
    h=depth*math.tan(math.radians(vf)/2)
    return {'u':.5+x/(2*h*aspect),'v':.5-y/(2*h),'depth':depth}

def convert_frame(frame, source_fps, destination_fps, source_base=1., destination_base=1.):
    """Convert frame offsets from the declared time origin, not absolute timeline labels."""
    frame=scalar(frame,'frame')
    rates=[scalar(x,'rate') for x in (source_fps,destination_fps,source_base,destination_base)]
    if frame<0 or any(not 1e-6<=x<=1e6 for x in rates):raise ValueError('nonnegative frame and rates within 1e-6..1e6 required')
    sf,df,sb,db=rates
    return frame/(sf/sb)*(df/db)

def witness():
    quarter=((0.,-1.,0.),(1.,0.,0.),(0.,0.,1.))
    basis=((1.,0.,0.),(0.,0.,1.),(0.,-1.,0.))
    parent=Pose((10.,3.,2.),quarter)
    local=Pose((2.,1.,-4.))
    world=compose(parent,local)
    restored=compose(Pose((-7.,4.,1.),basis),reparent_preserving_world(world,Pose((-7.,4.,1.),basis)))
    camera=Pose((3.,2.,7.),quarter)
    point=world_point(camera,(2.,1.,-10.))
    source=project(camera,point,70.,16/9)
    converted=change_world_basis(camera,basis,.5)
    target_point=scale(mv(basis,point),.5)
    destination=project(converted,target_point,70.,16/9,near=.005)
    # Deliberately wrong for the declared unchanged camera-local convention:
    # conjugation plus a matching inverse round-trips, yet changes the image.
    wrong=Pose(converted.position,mm(mm(basis,camera.orientation),transpose(basis)))
    wrong_image=project(wrong,target_point,70.,16/9,near=.005)
    wrong_roundtrip=Pose(scale(mv(transpose(basis),wrong.position),2.),mm(mm(transpose(basis),wrong.orientation),basis))
    wrong_roundtrip_error=max(abs(a-b) for ra,rb in zip(wrong_roundtrip.orientation,camera.orientation) for a,b in zip(ra,rb))
    frozen_parent=[]
    for frame,x in ((0,0.),(15,3.),(30,6.)):
        actual_camera=compose(Pose((x,0.,0.)),Pose((0.,0.,2.)))
        correct=project(actual_camera,(0.,1.,-10.),70.,16/9)
        stale=project(Pose((0.,0.,2.)),(0.,1.,-10.),70.,16/9)
        frozen_parent.append({'frame':frame,'normalized_image_error':math.hypot(correct['u']-stale['u'],correct['v']-stale['v'])})
    def two_turn_error(at):
        angle=4*math.pi*at;c=math.cos(angle);s=math.sin(angle)
        r=((c,-s,0.),(s,c,0.),(0.,0.,1.))
        return max(abs(a-b) for ra,rb in zip(r,IDENTITY) for a,b in zip(ra,rb))
    winding={str(at):two_turn_error(at) for at in (0.,.25,.5,.75,1.)}
    return {'scope':'synthetic standard-library rigid-transform and pinhole math only','runtime_tested':False,'world_position':world.position,'expected_world_position':[9.,5.,-2.],'reparent_position_error':math.dist(world.position,restored.position),'projected_source':source,'projected_destination':destination,'normalized_image_error':math.hypot(source['u']-destination['u'],source['v']-destination['v']),'negative_controls':{'wrong_conjugation_orientation_roundtrip_error':wrong_roundtrip_error,'wrong_conjugation_image_error':math.hypot(source['u']-wrong_image['u'],source['v']-wrong_image['v']),'frozen_parent_samples':frozen_parent,'two_turn_rotation_error_against_static_identity':winding},'limits':['No installed Eclipse/Forge/Blender/Studio execution.','No lens shift, distortion, non-square pixels, occlusion, clipping or skinning simulation.','World-basis conversion retains camera-local convention; it is not universal conjugation.','A round-trip alone can pass a mutually consistent wrong conversion; use asymmetric projected landmarks.','Winding counterexample critiques sparse sampling, not the actual companion algorithm.']}

if __name__=='__main__':print(json.dumps(witness(),indent=2,allow_nan=False))
