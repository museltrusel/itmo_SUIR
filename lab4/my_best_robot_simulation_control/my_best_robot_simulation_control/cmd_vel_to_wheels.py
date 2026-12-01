"""Node: converts /cmd_vel (Twist) into wheel speeds for a diff drive robot."""

import rclpy
from geometry_msgs.msg import Twist
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray


def wheel_speeds(linear, angular, wheel_radius, wheel_separation):
    """Return (left, right) wheel angular speeds in rad/s.

    Inverse kinematics of a differential drive platform:
        v_left  = v - w * L / 2
        v_right = v + w * L / 2
        omega   = v_wheel / r
    """
    half_separation = wheel_separation / 2.0
    left = (linear - angular * half_separation) / wheel_radius
    right = (linear + angular * half_separation) / wheel_radius
    return left, right


class CmdVelToWheels(Node):
    """Listens to /cmd_vel and publishes wheel speeds to the controller."""

    def __init__(self):
        super().__init__('cmd_vel_to_wheels')

        # Parameters of the system (table 13.1, variant 9) and topic names.
        self.declare_parameter('wheel_radius', 0.12)
        self.declare_parameter('wheel_separation', 0.21)
        self.declare_parameter('cmd_vel_topic', '/cmd_vel')
        self.declare_parameter(
            'commands_topic', '/velocity_controller/commands')

        self.wheel_radius = self.get_parameter('wheel_radius').value
        self.wheel_separation = self.get_parameter('wheel_separation').value
        cmd_vel_topic = self.get_parameter('cmd_vel_topic').value
        commands_topic = self.get_parameter('commands_topic').value

        self.publisher = self.create_publisher(
            Float64MultiArray, commands_topic, 10)
        self.subscription = self.create_subscription(
            Twist, cmd_vel_topic, self.cmd_vel_callback, 10)

        self.get_logger().info(
            f'Listening {cmd_vel_topic}, publishing to {commands_topic} '
            f'(r={self.wheel_radius} m, L={self.wheel_separation} m)')

    def cmd_vel_callback(self, msg):
        left, right = wheel_speeds(
            msg.linear.x, msg.angular.z,
            self.wheel_radius, self.wheel_separation)

        # Order of the values must match the "joints" list of the
        # velocity_controller: [wheel_left_joint, wheel_right_joint].
        command = Float64MultiArray()
        command.data = [left, right]
        self.publisher.publish(command)


def main(args=None):
    rclpy.init(args=args)
    node = CmdVelToWheels()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
