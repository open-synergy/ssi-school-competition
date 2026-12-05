import setuptools

with open('VERSION.txt', 'r') as f:
    version = f.read().strip()

setuptools.setup(
    name="odoo14-addons-open-synergy-ssi-school-competition",
    description="Meta package for open-synergy-ssi-school-competition Odoo addons",
    version=version,
    install_requires=[
        'odoo14-addon-ssi_school_competition',
        'odoo14-addon-ssi_school_competition_operating_unit',
    ],
    classifiers=[
        'Programming Language :: Python',
        'Framework :: Odoo',
        'Framework :: Odoo :: 14.0',
    ]
)
