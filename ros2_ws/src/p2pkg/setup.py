from setuptools import find_packages, setup
import os
from glob import glob


package_name = 'p2pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
	    (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='gca21-docker',
    maintainer_email='gca21-docker@todo.todo',
    description='TODO: Package description',
    license='Apache-2.0',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
		'nodopub_ejercicio2 = p2pkg.nodopub_ejercicio2:main',
		'nodosub_ejercicio2 = p2pkg.nodosub_ejercicio2:main',
        'fib_server = p2pkg.ejercicios_fibServer:main',
        'fib_client= p2pkg.ejercicios_fibClient:main',
        ],
    },
)
