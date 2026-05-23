from setuptools import setup, find_packages
import os
from glob import glob

package_name = 'yasmin_roser'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(where='.', exclude=['test']),  
    package_dir={'': '.'},  
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'config'), glob('yasmin_roser/config/*.yaml')),
    ],
    install_requires=[
        'setuptools',
        'pyyaml',
        'gtts',
        'speechrecognition',
        'expiringdict'
    ],
    zip_safe=False, 
    maintainer='ubuntu',
    maintainer_email='jgonzg22@estudianes.unileon.es',
    description='Navegación con FSM y voz para TurtleBot3 usando Yasmin',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'navigation_yasmin = yasmin_roser.navigation_yasmin:main',
        ],
    },
)