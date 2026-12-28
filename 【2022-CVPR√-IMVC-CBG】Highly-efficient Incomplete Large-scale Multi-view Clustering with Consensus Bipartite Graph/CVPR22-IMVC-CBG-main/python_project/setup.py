from setuptools import setup, find_packages

setup(
    name='imvc-cbg',
    version='1.0.0',
    description='IMVC-CBG: Highly-efficient Incomplete Large-scale Multi-view Clustering with Consensus Bipartite Graph',
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    author='Siwei Wang',
    author_email='wangsiwei13@nudt.edu.cn',
    url='https://github.com/wangsiwei2010/CVPR22-IMVC-CBG',
    packages=find_packages(),
    install_requires=[
        'numpy>=1.19.0',
        'scipy>=1.5.0',
        'scikit-learn>=0.23.0',
    ],
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: Science/Research',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Topic :: Scientific/Engineering :: Artificial Intelligence',
    ],
    python_requires='>=3.7',
)