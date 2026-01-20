from setuptools import setup, find_packages

setup(
    name="Topsis-Anshika-ROLLNO",
    version="0.0.1",
    author="Anshika",
    description="TOPSIS Command Line Tool",
    packages=find_packages(),
    install_requires=["pandas", "numpy"],
    entry_points={
        "console_scripts": [
            "topsis=topsis.topsis:main"
        ]
    }
)
