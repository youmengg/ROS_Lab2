#!/usr/bin/env python3
import rospy
from geometry_msgs.msg import Twist

def move_turtle():
    # Create a new publisher to control turtle velocity
    pub = rospy.Publisher('/turtle1/cmd_vel', Twist, queue_size=10)
    rospy.init_node('turtle_controller', anonymous=True)
    rate = rospy.Rate(10)  # 10 Hz

    vel_msg = Twist()
    vel_msg.linear.x = 1.0   # move forward
    vel_msg.angular.z = 1.0  # turn to make a circle

    while not rospy.is_shutdown():
        rospy.loginfo("Moving turtle...")
        pub.publish(vel_msg)
        rate.sleep()

if __name__ == '__main__':
    try:
        move_turtle()
    except rospy.ROSInterruptException:
        pass

