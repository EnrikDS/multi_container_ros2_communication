import rclpy
from rclpy.node import Node
from rclpy.executors import MultiThreadedExecutor  # or SingleThreadedExecutor


from std_msgs.msg import String
from nav_msgs.msg import Odometry

class PlannerSubscriber(Node):

    def __init__(self):
        super().__init__('planner_subscriber')
        self.subscription = self.create_subscription(
            Odometry,
            'odom',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning
        self.get_logger().info('Planner subscriber initialised')

    def listener_callback(self, msg):
        self.get_logger().info('I heard: "%s"' % msg.data)


class PlannerPublisher(Node):

    def __init__(self):
        super().__init__('planner_publisher')
        self.publisher_ = self.create_publisher(String, 'planned_path', 10)
        timer_period = 0.1  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = 'Hello World: %d' % self.i
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.i += 1


def main(args=None):
    rclpy.init(args=args)

    pub = PlannerPublisher()
    print("Creating Publisher")
    sub = PlannerSubscriber()
    print("Creating subscriber")
    executor = MultiThreadedExecutor()  #
    executor.add_node(pub)
    executor.add_node(sub)

    try:
        executor.spin()
    except KeyboardInterrupt:
        pass
    finally:
        executor.shutdown()
        pub.destroy_node()
        sub.destroy_node()
        rclpy.shutdown()



if __name__ == '__main__':
    main()