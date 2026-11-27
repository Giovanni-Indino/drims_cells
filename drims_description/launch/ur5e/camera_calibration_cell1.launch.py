""" Static transform publisher acquired via MoveIt 2 hand-eye calibration """
""" EYE-TO-HAND: table_top -> oak-d-base-frame """
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    nodes = [
        Node(
            package="tf2_ros",
            executable="static_transform_publisher",
            output="log",
            arguments=[
                "--frame-id",
                "table_top",
                "--child-frame-id",
                "oak-d-base-frame",
                "--x",
                "0.664051",
                "--y",
                "0.810271",
                "--z",
                "0.601530",
                "--qx",
                "-0.706189",
                "--qy",
                "-0.005357",
                "--qz",
                "0.707918",
                "--qw",
                "0.010991"
                # Original MoveIt2 hand-eye result (~5.7 deg off straight-down,
                # causing an X/Y bias on the ray-cast dice_detector position
                # -- see dice_localizer_stable.py's calculate_position()):
                # "--qx", "-0.6785869107932895",
                # "--qy", "-0.03885605965243166",
                # "--qz", "0.7334739540954349",
                # "--qw", "0.005096056506235949",
                #"--qx",
                # "-0.694337",
                # "--qy",
                # "-0.0213296",
                # "--qz",
                # "0.719333",
                # "--qw",
                # "-0.00139696"
                # "--roll",
                # "0.751981",
                # "--pitch",
                # "-1.52302",
                # "--yaw",
                # "-2.41781",

                #seconda calibrazione 
                # --x 0.834068 --y 0.819215 --z 0.587718 --qx -0.021189 --qy 0.763727 --qz 0.014941 --qw 0.645018
                #--x 0.664051 --y 0.810271 --z 0.601530 --qx -0.706189 --qy -0.005357 --qz 0.707918 --qw 0.010991

            ],
        ),
    ]
    return LaunchDescription(nodes)
