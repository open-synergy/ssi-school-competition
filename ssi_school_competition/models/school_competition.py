# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import UserError, ValidationError

from odoo.addons.ssi_decorator import ssi_decorator


class SchoolCompetition(models.Model):
    """Represents a competition joined by students of a school.

    A competition is a standalone transaction document that records the
    event (school, talent type, level, organizer, dates and location)
    together with the participating students and their results. It is
    made in draft, confirmed, approved and thereby done, or cancelled.
    Approval is required before the document turns done. The lines can
    only be changed while the document is in draft, and a competition
    needs at least one participant before it can be confirmed.
    """

    _name = "school_competition"
    _inherit = [
        "mixin.transaction_cancel",
        "mixin.transaction_done",
        "mixin.transaction_confirm",
    ]
    _description = "School Competition"
    _order = "date_start desc, id desc"

    # Multiple approval attribute
    _approval_from_state = "draft"
    _approval_to_state = "done"
    _approval_state = "confirm"
    _after_approved_method = "action_done"

    # Attributes related to add element on view automatically
    _automatically_insert_view_element = True
    _automatically_insert_done_policy_fields = False
    _automatically_insert_done_button = False
    _automatically_insert_restart_approval_button = False

    _statusbar_visible_label = "draft,confirm,done"
    _policy_field_order = [
        "confirm_ok",
        "approve_ok",
        "reject_ok",
        "cancel_ok",
        "restart_ok",
        "manual_number_ok",
    ]
    _header_button_order = [
        "action_confirm",
        "action_approve_approval",
        "action_reject_approval",
        "%(ssi_transaction_cancel_mixin.base_select_cancel_reason_action)d",
        "action_restart",
    ]

    # Attributes related to add element on search view automatically
    _state_filter_order = [
        "dom_draft",
        "dom_confirm",
        "dom_reject",
        "dom_done",
        "dom_cancel",
    ]

    # Sequence attribute
    _create_sequence_state = "done"

    # Redeclare the state selection so that the translation entries of
    # the state values belong to this module. The values and labels are
    # identical with the mixins, only the module is recorded.
    state = fields.Selection(
        selection_add=[
            ("draft", "Draft"),
            ("confirm", "Waiting for Approval"),
            ("reject", "Rejected"),
            ("done", "Done"),
            ("cancel", "Cancelled"),
        ],
        ondelete={
            "confirm": "set default",
            "reject": "set default",
            "done": "set default",
            "cancel": "set default",
        },
    )

    company_id = fields.Many2one(
        string="Company",
        comodel_name="res.company",
        required=True,
        default=lambda self: self.env.company,
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Company the competition belongs to.",
    )
    school_id = fields.Many2one(
        string="School",
        comodel_name="school",
        required=True,
        ondelete="restrict",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="School whose students take part in the competition.",
    )
    talent_type = fields.Selection(
        string="Talent Type",
        selection=[
            ("academic", "Academic"),
            ("non_academic", "Non-Academic"),
        ],
        required=True,
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Whether the competition measures an academic or a "
        "non-academic talent.",
    )
    level_id = fields.Many2one(
        string="Level",
        comodel_name="school_competition_level",
        required=True,
        ondelete="restrict",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Level at which the competition is held, e.g. city, "
        "province or national.",
    )
    organizer_partner_id = fields.Many2one(
        string="Organizer",
        comodel_name="res.partner",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Partner that organizes the competition.",
    )
    date_start = fields.Date(
        string="Start Date",
        required=True,
        default=lambda self: fields.Date.context_today(self),
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="First day of the competition.",
    )
    date_end = fields.Date(
        string="End Date",
        required=True,
        default=lambda self: fields.Date.context_today(self),
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Last day of the competition. It cannot be before the start " "date.",
    )
    location = fields.Char(
        string="Location",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Place where the competition is held.",
    )
    academic_year_id = fields.Many2one(
        string="Academic Year",
        comodel_name="school_academic_year",
        ondelete="restrict",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Academic year in which the competition takes place. " "Optional.",
    )
    participant_ids = fields.One2many(
        string="Participants",
        comodel_name="school_competition_participant",
        inverse_name="competition_id",
        readonly=True,
        states={"draft": [("readonly", False)]},
        help="Students taking part in the competition, each with the "
        "result, rank and certificate. They can only be changed while "
        "the competition is in draft.",
    )

    @api.constrains("date_start", "date_end")
    def _check_date_range(self):
        """Enforce that the competition does not end before it starts.

        Runs on every create or write touching ``date_start`` or
        ``date_end`` and delegates the test to
        ``_check_date_range_condition``.

        :raises ValidationError: ``date_end`` is before ``date_start``.
        """
        for record in self.sudo():
            if not record._check_date_range_condition():
                error_message = (
                    _(
                        """
Context: Set competition dates
Database ID: %s
Problem: End Date is before Start Date
Solution: Set an End Date that is the same as or later than the Start Date
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def _check_date_range_condition(self):
        """Return whether the competition dates are in order.

        Extension point of the ``_check_date_range`` constraint:
        override it to change the rule. A record still missing one of
        the dates is accepted, otherwise ``date_end`` must not be
        before ``date_start``.

        :return: ``True`` when the date range is valid.
        :raises ValueError: ``self`` is not a single record.
        """
        self.ensure_one()
        if not self.date_start or not self.date_end:
            return True
        return self.date_end >= self.date_start

    @ssi_decorator.pre_confirm_check()
    def _10_check_participant(self):
        """Require at least one participant before confirming.

        ``pre_confirm_check`` hook fired by ``action_confirm`` while the
        document is still in draft.

        :raises ValueError: ``self`` is not a single record.
        :raises UserError: the competition has no participant line.
        """
        self.ensure_one()
        if not self.participant_ids:
            error_message = (
                _(
                    """
Context: Confirm competition
Database ID: %s
Problem: The competition has no participant
Solution: Add at least one participant before confirming the competition
"""
                )
                % (self.id,)
            )
            raise UserError(error_message)

    @api.model
    def _get_policy_field(self):
        res = super()._get_policy_field()
        policy_field = [
            "confirm_ok",
            "approve_ok",
            "reject_ok",
            "restart_ok",
            "restart_approval_ok",
            "done_ok",
            "cancel_ok",
            "manual_number_ok",
        ]
        res += policy_field
        return res

    @ssi_decorator.insert_on_form_view()
    def _insert_form_element(self, view_arch):
        if self._automatically_insert_view_element:
            view_arch = self._reconfigure_statusbar_visible(view_arch)
        return view_arch
