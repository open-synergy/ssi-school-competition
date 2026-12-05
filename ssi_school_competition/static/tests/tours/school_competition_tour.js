// Copyright 2026 OpenSynergy Indonesia
// Copyright 2026 PT. Simetri Sinergi Indonesia
// License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

odoo.define("ssi_school_competition.school_competition_tour", function (require) {
    "use strict";

    var tour = require("web_tour.tour");

    // Flow 1 of every school_competition IK: open the School > Student
    // Activities > Competitions menu. "Student Activities" is a level-2 menu
    // with its own dropdown toggle, so it is a step of its own.
    function openCompetitionList() {
        return [
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the School app",
                trigger: '.o_app[data-menu-xmlid="ssi_school.menu_school_root"]',
            },
            {
                content: "Open the Student Activities menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="ssi_school.menu_school_student_activity"]',
            },
            {
                content: "Open the Competitions menu",
                trigger:
                    ".o_menu_sections " +
                    '[data-menu-xmlid="ssi_school_competition.school_competition_menu"]',
            },
            {
                // Gate on the destination action, not on any list view.
                content: "Competitions list is displayed",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(Competitions)",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only.
                },
            },
        ];
    }

    // Opens the record identified by its unique marker, stored in the
    // document number (display name); the delete tour uses the Level
    // column instead, because its document number must stay "/".
    function openRecord(marker) {
        return [
            {
                content: "Open the record",
                trigger: ".o_data_row:contains(" + marker + ") .o_data_cell:first",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Form is open",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },
        ];
    }

    // Selects an option from a many2one autocomplete dropdown.
    function pickMany2one(fieldName, label) {
        return [
            {
                content: "Type the " + fieldName + " value",
                trigger: ".o_field_many2one[name='" + fieldName + "'] input",
                run: "text " + label,
            },
            {
                content: "Pick " + label + " from the dropdown",
                trigger: ".ui-autocomplete .ui-menu-item a:contains(" + label + ")",
            },
        ];
    }

    // IK: docs/school_competition/01-create.md
    tour.register(
        "ssi_school_competition_school_competition_create",
        {test: true, url: "/web"},
        [].concat(
            openCompetitionList(),
            [
                {
                    content: "Click New",
                    trigger: ".o_list_button_add",
                    extra_trigger: ".o_list_view",
                },
                {
                    content: "Form is open in edit mode",
                    trigger: ".o_form_view.o_form_editable",
                    run: function () {
                        // Assertion only.
                    },
                },
            ],
            pickMany2one("school_id", "TOUR SC Create School"),
            [
                {
                    content: "Select the Talent Type",
                    trigger: ".o_field_widget[name='talent_type']",
                    extra_trigger: ".o_form_view.o_form_editable",
                    run: function () {
                        var $select = $(".o_field_widget[name='talent_type']");
                        $select.val(
                            $select.find("option:contains(Non-Academic)").val()
                        );
                        $select.trigger("change");
                    },
                },
            ],
            pickMany2one("level_id", "TOUR SC Create Level"),
            [
                {
                    content: "Open the Participants tab",
                    trigger: ".o_notebook .nav-link:contains(Participants)",
                },
                {
                    content: "Add a participant line",
                    trigger: ".o_field_x2many_list_row_add a",
                    extra_trigger: ".o_form_view.o_form_editable",
                },
            ],
            pickMany2one("student_id", "TOUR SC Create Student"),
            [
                {
                    content: "Save the record",
                    trigger: ".o_form_button_save",
                },
                {
                    content: "Record is saved",
                    trigger: ".o_form_view.o_form_readonly",
                    run: function () {
                        // Assertion only.
                    },
                },
                {
                    content: "Status is Draft",
                    trigger:
                        ".o_statusbar_status .o_arrow_button[data-value='draft'].btn-primary",
                    run: function () {
                        // Assertion only.
                    },
                },
            ]
        )
    );

    // IK: docs/school_competition/02-edit.md
    tour.register(
        "ssi_school_competition_school_competition_edit",
        {test: true, url: "/web"},
        [].concat(openCompetitionList(), openRecord("TOUR-SC-EDIT"), [
            {
                content: "Click the Edit button",
                trigger: ".o_form_button_edit",
            },
            {
                content: "Form is now editable",
                trigger: ".o_form_view.o_form_editable",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Change Location",
                trigger: ".o_field_widget[name='location']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOUR-SC-EDIT-DONE",
            },
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
            },
            {
                content: "Record is saved",
                trigger: ".o_form_view.o_form_readonly",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/school_competition/03-delete.md
    tour.register(
        "ssi_school_competition_school_competition_delete",
        {test: true, url: "/web"},
        [].concat(openCompetitionList(), openRecord("TOUR-SC-DELETE"), [
            {
                content: "Open the Action menu",
                trigger: ".o_cp_action_menus button:contains(Action)",
            },
            {
                content: "Click Delete",
                // Match the EXACT label: "Archive" shares the menu.
                trigger: ".o_cp_action_menus .o_menu_item a",
                run: function () {
                    var $delete = $(".o_cp_action_menus .o_menu_item a").filter(
                        function () {
                            return $(this).text().trim() === "Delete";
                        }
                    );
                    $delete[0].click();
                },
            },
            {
                content: "Confirm deletion",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            {
                content: "Click the list breadcrumb to return to the list",
                trigger: ".breadcrumb-item.o_back_button a:contains(Competitions)",
            },
            {
                content: "Back to the list",
                trigger: ".o_list_view",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/school_competition/04-confirm.md
    tour.register(
        "ssi_school_competition_school_competition_confirm",
        {test: true, url: "/web"},
        [].concat(openCompetitionList(), openRecord("TOUR-SC-CONFIRM"), [
            {
                content: "Click the Confirm button",
                trigger: ".o_statusbar_buttons button[name='action_confirm']",
                extra_trigger: ".o_form_view",
            },
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            {
                content: "Status is Waiting for Approval",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='confirm'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/school_competition/05-approve.md
    tour.register(
        "ssi_school_competition_school_competition_approve",
        {test: true, url: "/web"},
        [].concat(openCompetitionList(), openRecord("TOUR-SC-APPROVE"), [
            {
                content: "Click the Approve button",
                trigger: ".o_statusbar_buttons button[name='action_approve_approval']",
                extra_trigger: ".o_form_view",
            },
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            {
                content: "Status is Done",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='done'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/school_competition/06-reject.md
    tour.register(
        "ssi_school_competition_school_competition_reject",
        {test: true, url: "/web"},
        [].concat(openCompetitionList(), openRecord("TOUR-SC-REJECT"), [
            {
                content: "Click the Reject button",
                trigger: ".o_statusbar_buttons button[name='action_reject_approval']",
                extra_trigger: ".o_form_view",
            },
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            {
                content: "Status is Rejected",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='reject'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/school_competition/12-restart.md
    tour.register(
        "ssi_school_competition_school_competition_restart",
        {test: true, url: "/web"},
        [].concat(openCompetitionList(), openRecord("TOUR-SC-RESTART"), [
            {
                content: "Click the Restart button",
                trigger: ".o_statusbar_buttons button[name='action_restart']",
                extra_trigger: ".o_form_view",
            },
            {
                content: "Confirm the dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            {
                content: "Status is Draft",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='draft'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );

    // IK: docs/school_competition/10-cancel.md
    tour.register(
        "ssi_school_competition_school_competition_cancel",
        {test: true, url: "/web"},
        [].concat(openCompetitionList(), openRecord("TOUR-SC-CANCEL"), [
            {
                content: "Click the Cancel button",
                trigger: ".o_statusbar_buttons button:enabled:contains('Cancel')",
                extra_trigger: ".o_form_view",
            },
            {
                // 14.0: no `.modal` prefix; the trigger is searched inside it.
                content: "Wizard is open",
                trigger: ".o_form_view",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Select the cancellation reason",
                trigger:
                    ".o_field_widget[name='cancel_reason_id'] " +
                    ".o_radio_item:contains(TOUR SC Cancel Reason) input",
                run: "click",
            },
            {
                content: "Confirm the wizard",
                trigger: ".modal-footer button[name='action_confirm']",
            },
            {
                content: "Confirm the Are you sure? dialog",
                trigger: ".modal-footer button.btn-primary",
                in_modal: true,
            },
            {
                content: "Status is Cancelled",
                trigger:
                    ".o_statusbar_status .o_arrow_button[data-value='cancel'].btn-primary",
                run: function () {
                    // Assertion only.
                },
            },
        ])
    );
});
