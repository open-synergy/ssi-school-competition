# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0 plain HttpCase does not set
# up ``cls.env`` in ``setUpClass``.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiSchoolCompetitionLevel(HttpSavepointCase):
    """Tour tests for the ``school_competition_level`` work instructions."""

    @classmethod
    def setUpClass(cls):
        """Create the records the edit and delete tours operate on."""
        super().setUpClass()
        cls.level_edit = cls.env["school_competition_level"].create(
            {"name": "TOUR-LEVEL-EDIT", "code": "/"}
        )
        cls.level_delete = cls.env["school_competition_level"].create(
            {"name": "TOUR-LEVEL-DELETE", "code": "/"}
        )

    def test_create(self):
        """Run the create tour for ``school_competition_level``.

        IK: docs/school_competition_level/01-create.md
        """
        self.start_tour(
            "/web",
            "ssi_school_competition_school_competition_level_create",
            login="admin",
        )

    def test_edit(self):
        """Run the edit tour for ``school_competition_level``.

        IK: docs/school_competition_level/02-edit.md
        """
        self.start_tour(
            "/web",
            "ssi_school_competition_school_competition_level_edit",
            login="admin",
        )

    def test_delete(self):
        """Run the delete tour for ``school_competition_level``.

        IK: docs/school_competition_level/03-delete.md
        """
        self.start_tour(
            "/web",
            "ssi_school_competition_school_competition_level_delete",
            login="admin",
        )
