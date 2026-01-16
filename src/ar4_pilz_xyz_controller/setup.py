from setuptools import setup
import os
from glob import glob

package_name = 'ar4_pilz_xyz_controller'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), 
         glob('launch/*.launch.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='amjad',
    maintainer_email='amjad@example.com',
    description='AR4 Pilz XYZ Controller',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'ar4_pilz_go_to_xyz = ar4_pilz_xyz_controller.ar4_pilz_go_to_xyz:main',
        ],
    },
)
