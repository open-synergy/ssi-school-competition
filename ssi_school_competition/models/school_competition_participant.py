# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class SchoolCompetitionParticipant(models.Model):
    """Represents one student taking part in a competition.

    A participant line names the student and records the result,
    rank and certificate earned in the competition. The class of the
    student is frozen when the student is chosen, so a later class
    change of the student does not alter the competition record. A
    student can take part in the same competition only once.
    """

    _name = "school_competition_participant"
    _description = "School Competition Participant"
    _order = "competition_id, id"

    competition_id = fields.Many2one(
        string="Competition",
        comodel_name="school_competition",
        required=True,
        ondelete="cascade",
        help="Competition this participant belongs to.",
    )
    student_id = fields.Many2one(
        string="Student",
        comodel_name="school_student",
        required=True,
        ondelete="restrict",
        help="Student taking part in the competition.",
    )
    homeroom_id = fields.Many2one(
        string="Homeroom",
        comodel_name="school_homeroom",
        compute="_compute_homeroom_id",
        store=True,
        readonly=False,
        compute_sudo=True,
        help="Homeroom of the active enrollment of the student, "
        "frozen when the student is chosen. A later change of class "
        "does not alter it.",
    )
    result = fields.Char(
        string="Achievement",
        help="Achievement of the student in the competition, "
        "e.g. Gold Medal or Finalist.",
    )
    rank = fields.Integer(
        string="Rank",
        help="Final rank of the student in the competition.",
    )
    certificate = fields.Binary(
        string="Certificate",
        attachment=True,
        help="Scan of the certificate earned by the student.",
    )
    certificate_filename = fields.Char(
        string="Certificate Filename",
        help="File name of the certificate.",
    )
    notes = fields.Text(
        string="Notes",
        help="Additional remarks about the participation.",
    )

    @api.depends("student_id")
    def _compute_homeroom_id(self):
        """Freeze the homeroom of the student when the student is set.

        Depends on ``student_id`` only, on purpose: the value follows
        the homeroom of the active enrollment at the time the student is
        chosen and is not recomputed when the student moves to another
        class later.
        """
        for record in self:
            result = False
            if record.student_id:
                result = record.student_id.active_enrollment_id.homeroom_id
            record.homeroom_id = result

    @api.constrains("competition_id", "student_id")
    def _check_unique_student(self):
        """Enforce one participant line per student in a competition.

        Runs on every create or write touching ``competition_id`` or
        ``student_id`` and delegates the test to
        ``_check_unique_student_condition``.

        :raises ValidationError: the student already takes part in the
            same competition.
        """
        for record in self.sudo():
            if not record._check_unique_student_condition():
                error_message = (
                    _(
                        """
Context: Set competition participant
Database ID: %s
Problem: Student '%s' already takes part in this competition
Solution: Remove the duplicate participant line
"""
                    )
                    % (record.id, record.student_id.name)
                )
                raise ValidationError(error_message)

    def _check_unique_student_condition(self):
        """Return whether the student appears only once.

        Extension point of the ``_check_unique_student`` constraint:
        override it to change the rule. Searches the other lines of the
        same competition for the same student.

        :return: ``True`` when no other line has the same student.
        :raises ValueError: ``self`` is not a single record.
        """
        self.ensure_one()
        duplicate = self.search(self._get_unique_student_criteria())
        return not duplicate

    def _get_unique_student_criteria(self):
        """Return the domain finding duplicate participant lines.

        Extension point of ``_check_unique_student_condition``. Matches
        the other lines (an ``id`` different from this one) of the same
        competition with the same student.

        :return: search domain for ``school_competition_participant``.
        :raises ValueError: ``self`` is not a single record.
        """
        self.ensure_one()
        return [
            ("id", "!=", self.id),
            ("competition_id", "=", self.competition_id.id),
            ("student_id", "=", self.student_id.id),
        ]
