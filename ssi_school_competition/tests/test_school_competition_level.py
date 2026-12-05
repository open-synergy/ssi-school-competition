# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolCompetitionLevel(
    YamlTransactionCase
):  # pylint: disable=too-few-public-methods
    """Cover the competition level master data.

    The scenarios exercise the five levels shipped as data, creating a
    level, changing its sequence and archiving it.
    """

    def test_school_competition_level(self):
        """Run the competition level scenarios."""
        self.run_yaml_scenario("test_school_competition_level.yaml")
