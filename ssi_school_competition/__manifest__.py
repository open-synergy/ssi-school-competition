# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).
{
    "name": "School Competition",
    "version": "14.0.1.0.1",
    "website": "https://simetri-sinergi.id",
    "author": "PT. Simetri Sinergi Indonesia, OpenSynergy Indonesia, "
    "Odoo Community Association (OCA)",
    "license": "AGPL-3",
    "installable": True,
    "application": False,
    "depends": [
        "ssi_school",
        "ssi_master_data_mixin",
        "ssi_transaction_confirm_mixin",
        "ssi_transaction_done_mixin",
        "ssi_transaction_cancel_mixin",
        "web_tour",
    ],
    "data": [
        "security/ir_module_category_data.xml",
        "security/ir_module_category/school_competition.xml",
        "security/res_groups/school_competition_level.xml",
        "security/res_groups/school_competition.xml",
        "security/ir_model_access/school_competition_level.xml",
        "security/ir_model_access/school_competition.xml",
        "security/ir_rule/school_competition.xml",
        "data/school_competition_level_data.xml",
        "ir_sequence/school_competition.xml",
        "sequence_template/school_competition.xml",
        "approval_template/school_competition.xml",
        "policy_template/school_competition.xml",
        "menu.xml",
        "views/school_competition_level.xml",
        "views/school_competition.xml",
        "views/assets.xml",
    ],
}
