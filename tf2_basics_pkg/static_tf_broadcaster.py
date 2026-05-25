#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TransformStamped
from tf2_ros import StaticTransformBroadcaster
import math

class MultiStaticTFBroadcaster(Node):
    def __init__(self):
        super().__init__('multi_static_tf_broadcaster')
        
        # Initialize the static transform broadcaster
        self.tf_broadcaster = StaticTransformBroadcaster(self)
        self.broadcast_static_transforms()

    def broadcast_static_transforms(self):
        transforms = []

        # ----------------------------------------------------
        # 1. Transform: map -> base_link
        # ----------------------------------------------------
        t1 = TransformStamped()
        t1.header.stamp = self.get_clock().now().to_msg()
        t1.header.frame_id = 'map'
        t1.child_frame_id = 'base_link'
        
        # Translation offsets in meters
        t1.transform.translation.x = 1.5
        t1.transform.translation.y = 2.0
        t1.transform.translation.z = 0.0
        
        # Rotation Yaw = 45 degrees
        yaw_rad = 45.0 * (math.pi / 180.0)
        t1.transform.rotation.x = 0.0
        t1.transform.rotation.y = 0.0
        t1.transform.rotation.z = math.sin(yaw_rad / 2.0)
        t1.transform.rotation.w = math.cos(yaw_rad / 2.0)
        transforms.append(t1)

        # ----------------------------------------------------
        # 2. Transform: base_link -> camera_link
        # ----------------------------------------------------
        t2 = TransformStamped()
        t2.header.stamp = self.get_clock().now().to_msg()
        t2.header.frame_id = 'base_link'
        t2.child_frame_id = 'camera_link'
        
        # Position offset: 0.2m forward, 0.5m upward
        t2.transform.translation.x = 0.2
        t2.transform.translation.y = 0.0
        t2.transform.translation.z = 0.5
        
        # Rotation Pitch = -15 degrees (pointing down)
        pitch_rad = -15.0 * (math.pi / 180.0)
        t2.transform.rotation.x = 0.0
        t2.transform.rotation.y = math.sin(pitch_rad / 2.0)
        t2.transform.rotation.z = 0.0
        t2.transform.rotation.w = math.cos(pitch_rad / 2.0)
        transforms.append(t2)
        
        # ----------------------------------------------------
        # 3. Transform: camera_link -> camera_optical_frame
        # ----------------------------------------------------
        t3 = TransformStamped()
        t3.header.stamp = self.get_clock().now().to_msg()
        t3.header.frame_id = 'camera_link'
        t3.child_frame_id = 'camera_optical_frame'
        
        # Optical sensor aligns with origin (zero translation offset)
        t3.transform.translation.x = 0.0
        t3.transform.translation.y = 0.0
        t3.transform.translation.z = 0.0
        
        # Quaternion rotations to map camera axes
        t3.transform.rotation.x = -0.5
        t3.transform.rotation.y = 0.5
        t3.transform.rotation.z = -0.5
        t3.transform.rotation.w = 0.5
        
        transforms.append(t3)

        # Broadcast all static links at once
        self.tf_broadcaster.sendTransform(transforms)
        self.get_logger().info('Broadcasted static coordinate links!')

def main(args=None):
    rclpy.init(args=args)
    node = MultiStaticTFBroadcaster()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
