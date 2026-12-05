# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

# HttpSavepointCase -- NOT HttpCase. In 14.0 plain HttpCase does not set
# up ``cls.env`` in ``setUpClass``.
from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiSchoolCompetition(HttpSavepointCase):
    """Tour tests for the ``school_competition`` work instructions."""

    @classmethod
    def setUpClass(cls):
        """Create the Pre-Condition fixtures of the competition tours.

        Each state-changing tour gets its own competition so that the
        tours never interfere with each other. The competitions are
        owned by the admin user explicitly, because ``cls.env`` runs as
        superuser and the internal user record rule would otherwise
        hide them from the tour session.
        """
        super().setUpClass()
        cls.admin = cls.env.ref("base.user_admin")
        cls.cancel_reason = cls.env["base.cancel_reason"].create(
            {
                "name": "TOUR SC Cancel Reason",
                "code": "TOUR-SC-CANCEL",
                "global_use": True,
            }
        )
        grade_type = cls.env["school_grade_type"].create(
            {"name": "TOUR SC Grade Type", "code": "GTSC", "sequence": 10}
        )
        cls.school = cls.env["school"].create(
            {
                "name": "TOUR SC School",
                "code": "SCHSC",
                "grade_type_id": grade_type.id,
            }
        )
        cls.level = cls.env["school_competition_level"].create(
            {"name": "TOUR SC Level", "code": "TOURSCLV"}
        )

        # 01-create.md -- the school, level and student the tour picks.
        create_school = cls.env["school"].create(
            {
                "name": "TOUR SC Create School",
                "code": "SCHSCC",
                "grade_type_id": grade_type.id,
            }
        )
        cls.env["school_competition_level"].create(
            {"name": "TOUR SC Create Level", "code": "TOURSCCLV"}
        )
        cls._create_student("Create", create_school, "CR")

        # 02-edit.md / 03-delete.md -- draft competitions.
        cls.competition_edit = cls._create_competition("TOUR-SC-EDIT", "ED")
        # The delete tour needs the document number to stay "/", so its
        # row marker is carried by a dedicated level shown in the list.
        level_delete = cls.env["school_competition_level"].create(
            {"name": "TOUR-SC-DELETE", "code": "TOURSCDLV"}
        )
        cls.competition_delete = cls._create_competition(
            "TOUR-SC-DELETE", "DL", level=level_delete, set_name=False
        )

        # 04-confirm.md -- draft competition to confirm.
        cls.competition_confirm = cls._create_competition("TOUR-SC-CONFIRM", "CO")

        # 05-approve.md / 06-reject.md -- waiting for approval.
        cls.competition_approve = cls._create_competition("TOUR-SC-APPROVE", "AP")
        cls.competition_approve.with_user(cls.admin).action_confirm()
        cls.competition_reject = cls._create_competition("TOUR-SC-REJECT", "RJ")
        cls.competition_reject.with_user(cls.admin).action_confirm()

        # 10-cancel.md -- draft competition to cancel.
        cls.competition_cancel = cls._create_competition("TOUR-SC-CANCEL", "CA")

        # 12-restart.md -- cancelled competition to restart.
        cls.competition_restart = cls._create_competition("TOUR-SC-RESTART", "RS")
        cls.competition_restart.with_user(cls.admin).action_cancel(cls.cancel_reason)

    @classmethod
    def _create_student(cls, label, school, suffix):
        """Create a student for the given school.

        :param label: marker used in the student name.
        :param school: ``school`` record the student belongs to.
        :param suffix: short unique code suffix.
        :return: the created ``school_student`` record.
        """
        contact = cls.env["res.partner"].create(
            {"name": "TOUR SC %s Student Contact" % label}
        )
        return cls.env["school_student"].create(
            {
                "name": "TOUR SC %s Student" % label,
                "code": "STUSC%s" % suffix,
                "contact_id": contact.id,
                "school_id": school.id,
            }
        )

    @classmethod
    def _create_competition(cls, location, suffix, level=None, set_name=True):
        """Create a draft competition with one participant.

        :param location: unique marker stored in the Location field and
            in the document number, which is the list column the tours
            anchor the row on.
        :param suffix: short unique code suffix for the student.
        :param level: ``school_competition_level`` record; defaults to
            the shared tour level.
        :param set_name: store the marker in the document number; keep
            it False when the document number must stay ``/``.
        :return: the created ``school_competition`` record.
        """
        student = cls._create_student(suffix, cls.school, suffix)
        values = {"name": location} if set_name else {}
        return cls.env["school_competition"].create(
            {
                **values,
                "school_id": cls.school.id,
                "talent_type": "academic",
                "level_id": (level or cls.level).id,
                "date_start": "2026-08-01",
                "date_end": "2026-08-02",
                "location": location,
                "user_id": cls.admin.id,
                "participant_ids": [(0, 0, {"student_id": student.id})],
            }
        )

    def test_create(self):
        """Run the create tour for ``school_competition``.

        IK: docs/school_competition/01-create.md
        """
        self.start_tour(
            "/web", "ssi_school_competition_school_competition_create", login="admin"
        )

    def test_edit(self):
        """Run the edit tour for ``school_competition``.

        IK: docs/school_competition/02-edit.md
        """
        self.start_tour(
            "/web", "ssi_school_competition_school_competition_edit", login="admin"
        )

    def test_delete(self):
        """Run the delete tour for ``school_competition``.

        IK: docs/school_competition/03-delete.md
        """
        self.start_tour(
            "/web", "ssi_school_competition_school_competition_delete", login="admin"
        )

    def test_confirm(self):
        """Run the confirm tour for ``school_competition``.

        IK: docs/school_competition/04-confirm.md
        """
        self.start_tour(
            "/web", "ssi_school_competition_school_competition_confirm", login="admin"
        )

    def test_approve(self):
        """Run the approve tour for ``school_competition``.

        IK: docs/school_competition/05-approve.md
        """
        self.start_tour(
            "/web", "ssi_school_competition_school_competition_approve", login="admin"
        )

    def test_reject(self):
        """Run the reject tour for ``school_competition``.

        IK: docs/school_competition/06-reject.md
        """
        self.start_tour(
            "/web", "ssi_school_competition_school_competition_reject", login="admin"
        )

    def test_cancel(self):
        """Run the cancel tour for ``school_competition``.

        IK: docs/school_competition/10-cancel.md
        """
        self.start_tour(
            "/web", "ssi_school_competition_school_competition_cancel", login="admin"
        )

    def test_restart(self):
        """Run the restart tour for ``school_competition``.

        IK: docs/school_competition/12-restart.md
        """
        self.start_tour(
            "/web", "ssi_school_competition_school_competition_restart", login="admin"
        )
