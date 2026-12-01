from glob import glob

from setuptools import find_packages, setup

package_name = 'my_best_robot_simulation_control'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/config', glob('config/*')),
        ('share/' + package_name + '/launch', glob('launch/*.launch.py')),
        ('share/' + package_name + '/urdf', glob('urdf/*')),
        ('share/' + package_name + '/worlds', glob('worlds/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='museltrusel',
    maintainer_email='museltrusel@example.com',
    description='Gazebo simulation of a differential drive robot with ros2_control, laboratory work 4 (variant 9).',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'cmd_vel_to_wheels = '
            'my_best_robot_simulation_control.cmd_vel_to_wheels:main',
        ],
    },
)
