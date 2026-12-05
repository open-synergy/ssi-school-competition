# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSchoolCompetition(
    YamlTransactionCase
):  # pylint: disable=too-few-public-methods
    """Cover the competition document and its participants.

    The scenarios exercise the participant lines and the homeroom
    frozen from the student, the constraints on the dates, the
    participants and the confirmation, and the confirm, approve, reject,
    cancel and restart workflow.
    """

    def test_school_competition(self):
        """Run the competition scenarios."""
        self.run_yaml_scenario("test_school_competition.yaml")
