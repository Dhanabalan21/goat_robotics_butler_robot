from setuptools import setup

package_name = 'butler_robot'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='dhanabalan',
    maintainer_email='dhanabalan@todo.todo',
    description='Butler Robot Navigation System',
    license='MIT',
    data_files=[
        (
            'share/ament_index/resource_index/packages',
            ['resource/' + package_name]
        ),
        (
            'share/' + package_name,
            ['package.xml']
        ),
    ],
    entry_points={
        'console_scripts': [
	    'mission_executor = butler_robot.mission_executor:main',
	    'order_manager = butler_robot.order_manager:main', 
	    'kitchen_timeout_mission = butler_robot.kitchen_timeout_mission:main',
	    'table_timeout_mission = butler_robot.table_timeout_mission:main',
	    'cancellation_mission = butler_robot.cancellation_mission:main',
	    'multi_order_mission = butler_robot.multi_order_mission:main',
	    'multi_order_timeout_mission = butler_robot.multi_order_timeout_mission:main',	
	    'multi_order_cancellation_mission = butler_robot.multi_order_cancellation_mission:main',
        ],
    },
)
