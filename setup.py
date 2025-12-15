from setuptools import setup, find_packages

setup(
    name="ish-cli",
    version="0.1.0",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "click",
        "anthropic",
        "pyyaml",
    ],
    entry_points="""
        [console_scripts]
        ish-cli=ish_cli.cli.main:cli
    """,
)
