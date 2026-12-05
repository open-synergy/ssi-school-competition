# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolCompetitionOperatingUnit(
    YamlTransactionCase
):  # pylint: disable=too-few-public-methods
    """Cover Operating Unit handling on the competition document.

    Includes the Operating Unit stored on the competition, the record
    rule visibility per Operating Unit, and the Operating Unit group
    implied by the Company data ownership group.
    """

    def test_school_competition_operating_unit(self):
        """Run every Operating Unit scenario for the competition."""
        self.run_yaml_scenario("test_school_competition_operating_unit.yaml")
