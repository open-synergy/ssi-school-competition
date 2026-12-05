# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import fields, models


class SchoolCompetitionLevel(models.Model):  # pylint: disable=too-few-public-methods
    """Represents a level at which a competition is held.

    Used to classify competitions, e.g. School, City, Province,
    National or International. The foundation can add, rename or
    archive levels freely. Each competition belongs to one level.
    """

    _name = "school_competition_level"
    _inherit = ["mixin.master_data"]
    _description = "School Competition Level"
    _order = "sequence asc, id"

    sequence = fields.Integer(
        string="Sequence",
        default=10,
        required=True,
        help="Display order of the level. Lower values appear first in the list.",
    )
