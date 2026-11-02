import copy
import math
import unittest
from camera_space_witness import Pose,compose,inverse,world_point,local_point,reparent_preserving_world,change_world_basis,restore_world_basis,vertical_fov,project,convert_frame,witness

Q=((0,-1,0),(1,0,0),(0,0,1))
B=((1,0,0),(0,0,1),(0,-1,0))

class CameraSpaceTests(unittest.TestCase):
    def assertVector(self,a,b):
        self.assertEqual(len(a),len(b))
        for x,y in zip(a,b):self.assertAlmostEqual(x,y,places=9)
    def test_asymmetric_parent_translation(self):self.assertVector(compose(Pose((10,3,2),Q),Pose((2,1,-4))).position,(9,5,-2))
    def test_order_is_not_commutative(self):self.assertNotEqual(compose(Pose((10,3,2),Q),Pose((2,1,-4))).position,compose(Pose((2,1,-4)),Pose((10,3,2),Q)).position)
    def test_inverse_composition(self):self.assertVector(compose(inverse(Pose((7,-2,5),Q)),Pose((7,-2,5),Q)).position,(0,0,0))
    def test_point_round_trip(self):
        pose=Pose((5,9,-7),Q);self.assertVector(local_point(pose,world_point(pose,(2,-1,4))),(2,-1,4))
    def test_reparent_preserves_world(self):
        world=Pose((11,7,-3),Q);parent=Pose((-4,8,9),B);result=compose(parent,reparent_preserving_world(world,parent));self.assertVector(result.position,world.position);self.assertEqual(result.orientation,world.orientation)
    def test_moving_parent_requires_new_local_solution(self):
        world=Pose((1,2,-3));a=Pose((0,0,0));b=Pose((3,2,1),Q);local=reparent_preserving_world(world,a);self.assertNotEqual(compose(b,local).position,world.position);self.assertVector(compose(b,reparent_preserving_world(world,b)).position,world.position)
    def test_basis_known_axis(self):self.assertVector(change_world_basis(Pose((1,2,3)),B).position,(1,3,-2))
    def test_basis_round_trip_with_units(self):
        p=Pose((7,-2,5),Q);r=restore_world_basis(change_world_basis(p,B,.25),B,.25);self.assertVector(r.position,p.position);self.assertEqual(r.orientation,p.orientation)
    def test_basis_changes_world_not_local(self):self.assertEqual(change_world_basis(Pose(),B).orientation,tuple(tuple(float(x) for x in row) for row in B))
    def test_reflection_rejected(self):
        with self.assertRaises(ValueError):Pose(orientation=((-1,0,0),(0,1,0),(0,0,1)))
    def test_scale_and_shear_rejected(self):
        for r in (((2,0,0),(0,1,0),(0,0,1)),((1,.2,0),(0,1,0),(0,0,1))):
            with self.assertRaises(ValueError):Pose(orientation=r)
    def test_nonfinite_and_bool_rejected(self):
        for x in (True,float('nan'),float('inf'),10**1000):
            with self.assertRaises(ValueError):Pose((x,0,0))
    def test_invalid_dimensions_rejected(self):
        with self.assertRaises(ValueError):Pose((1,2))
        for value in (((1,0,0),(0,1,0)),((1,0),(0,1),(0,0))):
            with self.assertRaises(ValueError):Pose(orientation=value)
    def test_nonpositive_units_rejected(self):
        for x in (0,-1,True,1e-7,1e7,float('nan'),float('inf')):
            with self.assertRaises(ValueError):change_world_basis(Pose(),B,x)
    def test_vertical_fov_identity(self):self.assertAlmostEqual(vertical_fov(70,16/9),70)
    def test_horizontal_square(self):self.assertAlmostEqual(vertical_fov(90,1,'horizontal'),90)
    def test_horizontal_widescreen(self):self.assertAlmostEqual(vertical_fov(90,2,'horizontal'),math.degrees(2*math.atan(.5)))
    def test_diagonal_square(self):self.assertAlmostEqual(vertical_fov(90,1,'diagonal'),math.degrees(2*math.atan(1/math.sqrt(2))))
    def test_max_axis_portrait(self):self.assertAlmostEqual(vertical_fov(70,.5,'max-axis'),70)
    def test_max_axis_landscape(self):self.assertAlmostEqual(vertical_fov(90,2,'max-axis'),vertical_fov(90,2,'horizontal'))
    def test_fov_boundaries(self):
        self.assertEqual(vertical_fov(1,1),1);self.assertEqual(vertical_fov(120,1),120)
    def test_invalid_fov_modes_and_ranges(self):
        for args in [(0,1,'vertical'),(121,1,'vertical'),(70,0,'vertical'),(70,-1,'vertical'),(70,1,'fisheye'),(True,1,'vertical'),(float('nan'),1,'vertical'),(70,float('inf'),'vertical'),(70,True,'vertical')]:
            with self.assertRaises(ValueError):vertical_fov(*args)
    def test_center_projection(self):
        p=project(Pose(),(0,0,-10),90,1);self.assertEqual((p['u'],p['v']),(0.5,0.5))
    def test_top_right_projection(self):
        p=project(Pose(),(10,10,-10),90,1);self.assertAlmostEqual(p['u'],1);self.assertAlmostEqual(p['v'],0)
    def test_rolled_camera_projects_world_up_to_right(self):
        p=project(Pose(orientation=Q),(0,10,-10),90,1);self.assertAlmostEqual(p['u'],1);self.assertAlmostEqual(p['v'],.5)
    def test_yawed_camera_forward(self):
        yaw=((0,0,1),(0,1,0),(-1,0,0));p=project(Pose(orientation=yaw),(-10,0,0),90,1);self.assertAlmostEqual(p['u'],.5);self.assertAlmostEqual(p['v'],.5)
    def test_behind_and_near_rejected(self):
        for z in (2,0,-.005,-.01):
            with self.assertRaises(ValueError):project(Pose(),(0,0,z),70,1)
        for near in (0,-1,True,float('nan')):
            with self.assertRaises(ValueError):project(Pose(),(0,0,-10),70,1,near=near)
    def test_projection_basis_and_unit_invariance(self):self.assertLess(witness()['normalized_image_error'],1e-12)
    def test_wrong_conversion_can_roundtrip_but_fail_image(self):
        result=witness()['negative_controls'];self.assertEqual(result['wrong_conjugation_orientation_roundtrip_error'],0);self.assertGreater(result['wrong_conjugation_image_error'],1)
    def test_frozen_parent_passes_start_but_fails_motion(self):
        values=witness()['negative_controls']['frozen_parent_samples'];self.assertEqual(values[0]['normalized_image_error'],0);self.assertGreater(values[1]['normalized_image_error'],0);self.assertGreater(values[2]['normalized_image_error'],values[1]['normalized_image_error'])
    def test_tiny_aspect_rejected(self):
        with self.assertRaises(ValueError):project(Pose(),(0,0,-10),70,1e-300)
    def test_two_turn_motion_evades_endpoint_and_midpoint_check(self):
        e=witness()['negative_controls']['two_turn_rotation_error_against_static_identity'];self.assertLess(max(e['0.0'],e['0.5'],e['1.0']),1e-12);self.assertEqual(e['0.25'],2);self.assertEqual(e['0.75'],2)
    def test_frame_conversion_is_offset_not_absolute_origin(self):
        source_label=46;source_origin=16;destination_origin=101
        self.assertEqual(destination_origin+convert_frame(source_label-source_origin,30,24),125)
    def test_bad_aspect_can_change_framing_without_pose_error(self):self.assertNotEqual(project(Pose(),(4,1,-10),70,2)['u'],project(Pose(),(4,1,-10),70,1)['u'])
    def test_frame_rate_conversion(self):self.assertEqual(convert_frame(30,30,24),24)
    def test_fractional_frame_rate_base(self):self.assertAlmostEqual(convert_frame(30,30,24,1.001),24.024)
    def test_invalid_rate(self):
        for args in ((1,0,24),(1,30,24,0),(1,30,24,1,0),(1,True,24),(-1,30,24),(1,30,24,float('nan')),(1,1e7,24),(1,30,24,1,1e-7)):
            with self.assertRaises(ValueError):convert_frame(*args)
    def test_no_input_mutation(self):
        p=[1,2,3];r=[[0,-1,0],[1,0,0],[0,0,1]];before=copy.deepcopy((p,r));Pose(p,r);self.assertEqual((p,r),before)

if __name__=='__main__':unittest.main(verbosity=2)
