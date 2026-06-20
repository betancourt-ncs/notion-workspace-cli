from setuptools import setup  # pylint: disable=import-error

# "notion" CLI shortcut activation

setup(
    name="notion-cli",
    version="1.0.0",
    py_modules=["main"],
    packages=["notion"],
    entry_points={
        "console_scripts": [
            "notion=main:main",
        ],
    },
)
